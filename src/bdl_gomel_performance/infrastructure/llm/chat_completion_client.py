"""Call and validate the shared Chat Completions HTTP API."""

import httpx
from pydantic import SecretStr

from bdl_gomel_performance.domain import LLMProviderError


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
        self._is_nemotron_lightning = (
            url.host == "integrate.api.nvidia.com"
            and model == "nvidia/nemotron-3.5-lightning-30b-a3b"
        )
        self._headers = (
            {"Authorization": f"Bearer {api_key.get_secret_value()}"} if api_key else {}
        )

    async def complete(
        self, instructions: str, chat: str, *, json_object: bool = False
    ) -> str:
        """Return the model's completed text for the given instructions and chat."""
        options: dict[str, object] = {}
        if self._is_nemotron_lightning:
            options["chat_template_kwargs"] = {"enable_thinking": False}
            if json_object:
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
            choice = response.json()["choices"][0]
            message = choice["message"]
            content = message["content"]
        except httpx.HTTPStatusError as exc:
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
