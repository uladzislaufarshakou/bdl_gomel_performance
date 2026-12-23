"""Call and validate the shared Chat Completions HTTP API."""

from asyncio import Lock, get_running_loop, sleep
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime

import httpx
from pydantic import SecretStr

from bdl_gomel_performance.domain import LLMProviderError
from bdl_gomel_performance.logging import get_logger


class ChatCompletionClient:
    """Send non-streaming requests to a configured chat model."""

    def __init__(
        self,
        client: httpx.AsyncClient,
        base_url: str,
        model: str,
        api_key: SecretStr | None,
    ) -> None:
        """Use a shared HTTP session with endpoint-specific credentials."""
        url = httpx.URL(base_url)
        if (
            url.scheme not in ("http", "https")
            or not url.host
            or (url.query or url.fragment or url.userinfo)
        ):
            raise ValueError(
                "Expected an HTTP(S) LLM base URL without credentials or a query"
            )
        self._client = client
        self._url = url.copy_with(path=f"{url.path.rstrip('/')}/chat/completions")
        self._model = model
        self._batch_interval = 2.0 if url.host == "integrate.api.nvidia.com" else 0.0
        self._batch_lock = Lock()
        self._next_batch_at = 0.0
        self._batch_backoff = 5.0
        self._is_nemotron_lightning = (
            url.host == "integrate.api.nvidia.com"
            and model == "nvidia/nemotron-3.5-lightning-30b-a3b"
        )
        self._headers = (
            {"Authorization": f"Bearer {api_key.get_secret_value()}"} if api_key else {}
        )

    async def complete(self, instructions: str, chat: str) -> str:
        """Return the model's completed text for the given instructions and chat."""
        return await self._request(instructions, chat, batch_moderation=False)

    async def complete_moderation_batch(self, instructions: str, chat: str) -> str:
        """Pace moderation requests and wait out any active provider cooldown."""
        async with self._batch_lock:
            loop = get_running_loop()
            wait = self._next_batch_at - loop.time()
            if wait > 0:
                await sleep(wait)
            self._next_batch_at = loop.time() + self._batch_interval
            return await self._request(instructions, chat, batch_moderation=True)

    async def _request(
        self, instructions: str, chat: str, *, batch_moderation: bool
    ) -> str:
        """Send a completion and validate the HTTP and completion status."""
        options: dict[str, object] = {}
        if self._is_nemotron_lightning:
            options["chat_template_kwargs"] = {"enable_thinking": False}
            if batch_moderation:
                options["response_format"] = {"type": "json_object"}
        try:
            response = await self._client.post(
                self._url,
                headers=self._headers,
                json={
                    "model": self._model,
                    "messages": [
                        {"role": "system", "content": instructions},
                        {"role": "user", "content": chat},
                    ],
                    "stream": False,
                    **options,
                },
            )
            response.raise_for_status()
            if batch_moderation:
                self._batch_backoff = 5.0
            choice = response.json()["choices"][0]
            message = choice["message"]
            content = message["content"]
        except httpx.HTTPStatusError as exc:
            if batch_moderation and exc.response.status_code == 429:
                self._defer_batches(exc.response.headers.get("Retry-After"))
            raise LLMProviderError(
                f"Chat completion returned HTTP {exc.response.status_code}"
            ) from None
        except httpx.RequestError:
            raise LLMProviderError("Chat completion request failed") from None
        except IndexError, KeyError, TypeError, ValueError:
            raise LLMProviderError("Invalid chat completion response") from None
        if (
            choice.get("finish_reason") != "stop"
            or message.get("refusal")
            or not isinstance(content, str)
        ):
            raise LLMProviderError("Chat completion did not return a complete answer")
        return content

    def _defer_batches(self, retry_after: str | None) -> None:
        """Respect the provider's cooldown before accepting another batch."""
        delay = self._parse_retry_after(retry_after)
        if delay is None:
            delay = self._batch_backoff
            self._batch_backoff = min(delay * 2, 60.0)
        self._next_batch_at = max(
            self._next_batch_at, get_running_loop().time() + delay
        )
        get_logger(__name__).warning(
            "chat_moderation_rate_limited", status=429, retry_in_seconds=delay
        )

    @staticmethod
    def _parse_retry_after(value: str | None) -> float | None:
        """Read a delay in seconds or an HTTP date from Retry-After."""
        if value is None:
            return None
        try:
            return float(max(0, int(value)))
        except ValueError:
            try:
                deadline = parsedate_to_datetime(value)
            except TypeError, ValueError, OverflowError:
                return None
            if deadline.tzinfo is None:
                deadline = deadline.replace(tzinfo=UTC)
            return max(0.0, (deadline - datetime.now(UTC)).total_seconds())
