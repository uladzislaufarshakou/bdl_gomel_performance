"""Verify provider routing, configuration, and validation over mocked HTTP."""

import json
from pathlib import Path
from types import SimpleNamespace

import httpx
import pytest
from pydantic import ValidationError

from bdl_gomel_performance.domain import LLMProviderError, Topic
from bdl_gomel_performance.infrastructure.llm import (
    LLMSettings,
    OpenAICompatibleProvider,
    OpenAINemotronProvider,
    chat_completion_client,
)

pytestmark = pytest.mark.usefixtures("isolate_llm_settings")


def _completion(content: str | None, finish_reason: str = "stop") -> httpx.Response:
    """Return a Chat Completions response."""
    return httpx.Response(
        200,
        json={
            "choices": [
                {"message": {"content": content}, "finish_reason": finish_reason}
            ]
        },
    )


async def test_openai_nemotron_routes_models_and_credentials(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Keep each hosted API's credential and model on its own request."""
    monkeypatch.setenv("LLM_PROVIDER", "openai_nemotron")
    monkeypatch.setenv("OPENAI_API_KEY", "openai-test")
    monkeypatch.setenv("OPENAI_MODEL", "openai-model")
    monkeypatch.setenv("NVIDIA_NEMOTRON_API_KEY", "nvidia-test")
    monkeypatch.setenv("NVIDIA_NEMOTRON_MODEL", "nvidia-model")
    requests: list[tuple[str, str, str | None]] = []
    responses = iter(
        [
            '{"score": 0.35}',
            '```json\n[{"name":"music","relevance":0.1},{"name":"games","relevance":0.8}]\n```',
            '["test"]',
        ]
    )

    def handle(request: httpx.Request) -> httpx.Response:
        assert request.method == "POST"
        body = json.loads(request.content)
        assert body["stream"] is False
        assert [message["role"] for message in body["messages"]] == ["system", "user"]
        requests.append(
            (str(request.url), body["model"], request.headers.get("authorization"))
        )
        if len(requests) == 3:
            assert json.loads(body["messages"][1]["content"]) == {
                "language_hint": "pl",
                "text": "test chat",
            }
        else:
            assert body["messages"][1]["content"] == "test chat"
        return _completion(next(responses))

    async with httpx.AsyncClient(transport=httpx.MockTransport(handle)) as client:
        provider = OpenAINemotronProvider(client, LLMSettings())
        assert await provider.analyze_toxicity("test chat") == 0.35
        assert await provider.extract_topics("test chat") == (
            Topic("games", 0.8),
            Topic("music", 0.1),
        )
        assert await provider.mask_bad_words("test chat", "pl") == "**** chat"

    openai_request = (
        "https://api.openai.com/v1/chat/completions",
        "openai-model",
        "Bearer openai-test",
    )
    assert requests == [
        openai_request,
        (
            "https://integrate.api.nvidia.com/v1/chat/completions",
            "nvidia-model",
            "Bearer nvidia-test",
        ),
        openai_request,
    ]


@pytest.mark.parametrize("token", [None, "local-test"])
async def test_openai_compatible_uses_one_endpoint(token: str | None) -> None:
    """Honor endpoint paths, model IDs, and optional bearer tokens."""
    settings = LLMSettings(
        openai_compatible_base_url="http://model.test/custom/v1/",
        openai_compatible_model="local-model",
        openai_compatible_api_key=token,
    )
    responses = iter(["0", "[]", "[]"])

    def handle(request: httpx.Request) -> httpx.Response:
        assert str(request.url) == "http://model.test/custom/v1/chat/completions"
        assert request.headers.get("authorization") == (
            f"Bearer {token}" if token else None
        )
        body = json.loads(request.content)
        assert body["model"] == "local-model"
        assert "chat_template_kwargs" not in body
        return _completion(next(responses))

    async with httpx.AsyncClient(transport=httpx.MockTransport(handle)) as client:
        provider = OpenAICompatibleProvider(client, settings)
        assert await provider.analyze_toxicity("hello") == 0
        assert await provider.extract_topics("hello") == ()
        assert await provider.mask_bad_words("hello") == "hello"


async def test_nemotron_masks_exact_spans_without_rewriting() -> None:
    """Apply the model's overlapping and repeated spans to each source occurrence."""
    settings = LLMSettings(
        openai_compatible_base_url="https://integrate.api.nvidia.com/v1",
        openai_compatible_model="nvidia/nemotron-3.5-lightning-30b-a3b",
    )

    def handle(request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content)
        assert body["chat_template_kwargs"] == {"enable_thinking": False}
        return _completion('["idiot", "complete idiot"]')

    async with httpx.AsyncClient(transport=httpx.MockTransport(handle)) as client:
        provider = OpenAICompatibleProvider(client, settings)
        assert await provider.mask_bad_words("a complete idiot, idiot!") == (
            "a **************, *****!"
        )


async def test_masking_rejects_spans_missing_from_the_message() -> None:
    """Reject model output that references text outside the original message."""
    settings = LLMSettings(openai_compatible_model="local-model")
    transport = httpx.MockTransport(lambda _: _completion('["invented"]'))
    async with httpx.AsyncClient(transport=transport) as client:
        provider = OpenAICompatibleProvider(client, settings)
        with pytest.raises(LLMProviderError, match="invalid redaction span"):
            await provider.mask_bad_words("hello")


async def test_nemotron_batch_demands_a_separate_valid_result_per_message() -> None:
    """Request a JSON object and reject missing, unmatched, or malformed entries."""
    settings = LLMSettings(
        openai_compatible_base_url="https://integrate.api.nvidia.com/v1",
        openai_compatible_model="nvidia/nemotron-3.5-lightning-30b-a3b",
    )

    def handle(request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content)
        assert body["response_format"] == {"type": "json_object"}
        assert body["chat_template_kwargs"] == {"enable_thinking": False}
        return _completion('{"4":"cleared","1":["idiot"],"0":[],"2":["made up"]}')

    async with httpx.AsyncClient(transport=httpx.MockTransport(handle)) as client:
        provider = OpenAICompatibleProvider(client, settings)
        assert await provider.mask_bad_words_batch(
            (
                "hello",
                "you idiot",
                "first unverified",
                "second unverified",
                "third unverified",
            )
        ) == ("hello", "you *****", None, None, None)


@pytest.mark.parametrize(("retry_after", "expected_wait"), [("12", 12), (None, 5)])
async def test_batch_requests_wait_after_rate_limit(
    monkeypatch: pytest.MonkeyPatch, retry_after: str | None, expected_wait: float
) -> None:
    """Wait for a provider cooldown and pace subsequent NVIDIA batches."""
    now = 100.0
    waits: list[float] = []

    async def advance(seconds: float) -> None:
        nonlocal now
        waits.append(seconds)
        now += seconds

    monkeypatch.setattr(chat_completion_client, "sleep", advance)
    monkeypatch.setattr(
        chat_completion_client,
        "get_running_loop",
        lambda: SimpleNamespace(time=lambda: now),
    )
    settings = LLMSettings(
        openai_compatible_base_url="https://integrate.api.nvidia.com/v1",
        openai_compatible_model="nvidia/nemotron-3.5-lightning-30b-a3b",
    )
    headers = {"Retry-After": retry_after} if retry_after is not None else {}
    responses = iter(
        [
            httpx.Response(429, headers=headers),
            _completion('{"0":[]}'),
            _completion('{"0":[]}'),
        ]
    )

    async with httpx.AsyncClient(
        transport=httpx.MockTransport(lambda _: next(responses))
    ) as client:
        provider = OpenAICompatibleProvider(client, settings)
        with pytest.raises(LLMProviderError, match="HTTP 429"):
            await provider.mask_bad_words_batch(("hello",))
        assert await provider.mask_bad_words_batch(("hello",)) == ("hello",)
        assert await provider.mask_bad_words_batch(("hello",)) == ("hello",)
    assert waits == [expected_wait, 2.0]


@pytest.mark.parametrize(
    "response",
    [
        httpx.Response(429),
        httpx.Response(200, json={"choices": []}),
        _completion(None),
        _completion("0.3", finish_reason="length"),
        _completion('"0.3"'),
        _completion("true"),
        _completion("1.1"),
        _completion('{"score": 1.1}'),
        _completion("NaN"),
    ],
)
async def test_invalid_toxicity_response(response: httpx.Response) -> None:
    """Reject endpoint failures, truncated output, and invalid scores."""
    settings = LLMSettings(openai_compatible_model="local-model")
    async with httpx.AsyncClient(
        transport=httpx.MockTransport(lambda _: response)
    ) as client:
        provider = OpenAICompatibleProvider(client, settings)
        with pytest.raises(LLMProviderError):
            await provider.analyze_toxicity("hello")


@pytest.mark.parametrize(
    "content", ['[{"name":"games","relevance":2}]', '[{"name":" ","relevance":0.2}]']
)
async def test_invalid_topic_response(content: str) -> None:
    """Require a nonempty topic label and a valid relevance score."""
    settings = LLMSettings(openai_compatible_model="local-model")
    transport = httpx.MockTransport(lambda _: _completion(content))
    async with httpx.AsyncClient(transport=transport) as client:
        with pytest.raises(LLMProviderError):
            await OpenAICompatibleProvider(client, settings).extract_topics("hello")


async def test_request_timeout() -> None:
    """Translate transport failures to the provider's domain error."""

    def timeout(request: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout("timed out", request=request)

    settings = LLMSettings(openai_compatible_model="local-model")
    async with httpx.AsyncClient(transport=httpx.MockTransport(timeout)) as client:
        with pytest.raises(LLMProviderError, match="request failed"):
            await OpenAICompatibleProvider(client, settings).mask_bad_words("hello")


def test_settings_load_dotenv_and_require_active_fields(tmp_path: Path) -> None:
    """Use dotenv for local configuration and hide secrets in validation errors."""
    with pytest.raises(ValidationError, match="OPENAI_COMPATIBLE_MODEL"):
        LLMSettings()
    with pytest.raises(ValidationError, match="NVIDIA_NEMOTRON_API_KEY") as error:
        LLMSettings(llm_provider="openai_nemotron", openai_api_key="secret-test-key")
    assert "secret-test-key" not in str(error.value)

    (tmp_path / ".env").write_text(
        "OPENAI_COMPATIBLE_MODEL=local-model\nPOSTGRES_USER=postgres\n"
    )
    assert LLMSettings().openai_compatible_model == "local-model"
