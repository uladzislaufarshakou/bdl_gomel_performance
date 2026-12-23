"""Exercise the Phase 4 analysis service through its Dishka container."""

import json

import httpx
import pytest
from dishka import make_async_container

from bdl_gomel_performance.analysis_provider import AnalysisProvider
from bdl_gomel_performance.application import AnalysisService
from bdl_gomel_performance.domain import (
    ChatMessage,
    ILLMProvider,
    LLMProviderError,
    Topic,
    ToxicityLevel,
)
from bdl_gomel_performance.infrastructure.llm import OpenAINemotronProvider

pytestmark = pytest.mark.usefixtures("isolate_llm_settings")


async def test_analysis_service(monkeypatch: pytest.MonkeyPatch) -> None:
    """Enrich chat and return matching analysis data without changing the input."""
    monkeypatch.setenv("OPENAI_COMPATIBLE_MODEL", "test-model")
    chat = ChatMessage.create("channel", "viewer", "boobs and games")

    async def handle(
        _transport: httpx.AsyncHTTPTransport, request: httpx.Request
    ) -> httpx.Response:
        messages = json.loads(request.content)["messages"]
        instructions, user = (message["content"] for message in messages)
        if "toxicity" in instructions:
            assert user == chat.content
            content = "0.6"
        elif "topics" in instructions:
            assert user == chat.content
            content = '[{"name":"games","relevance":0.9}]'
        else:
            assert json.loads(user) == {
                "language_hint": "ukr",
                "text": "***** and games",
            }
            content = '"***** and games"'
        return httpx.Response(
            200,
            json={
                "choices": [{"message": {"content": content}, "finish_reason": "stop"}]
            },
        )

    monkeypatch.setattr(httpx.AsyncHTTPTransport, "handle_async_request", handle)
    container = make_async_container(AnalysisProvider())
    try:
        client = await container.get(httpx.AsyncClient)
        service = await container.get(AnalysisService)
        enriched, result = await service.analyze(chat, "ukr")
        assert enriched.content == chat.content
        assert (
            chat.masked_content is None
            and chat.toxicity_score is None
            and chat.topics == ()
        )
        assert enriched.masked_content == "***** and games"
        assert enriched.toxicity_score == result.toxicity_score == 0.6
        assert enriched.topics == result.topics == (Topic("games", 0.9),)
        assert enriched.message_id == result.message_id == chat.message_id
        assert result.toxicity_level == ToxicityLevel.MEDIUM
        assert result.provider == "OpenAICompatibleProvider"
    finally:
        await container.close()
    assert client.is_closed


async def test_analysis_failure_leaves_message_unchanged(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Propagate analysis errors without leaving partially enriched chat."""
    monkeypatch.setenv("OPENAI_COMPATIBLE_MODEL", "test-model")
    chat = ChatMessage.create("channel", "viewer", "hello")

    async def unavailable(
        _transport: httpx.AsyncHTTPTransport, _request: httpx.Request
    ) -> httpx.Response:
        return httpx.Response(503)

    monkeypatch.setattr(httpx.AsyncHTTPTransport, "handle_async_request", unavailable)
    container = make_async_container(AnalysisProvider())
    try:
        with pytest.raises(ExceptionGroup) as error:
            await (await container.get(AnalysisService)).analyze(chat)
        assert all(isinstance(exc, LLMProviderError) for exc in error.value.exceptions)
        assert (
            chat.masked_content is None
            and chat.toxicity_score is None
            and chat.topics == ()
        )
    finally:
        await container.close()


async def test_container_selects_hosted_provider(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Resolve the hosted provider when enabled in the environment."""
    monkeypatch.setenv("LLM_PROVIDER", "openai_nemotron")
    monkeypatch.setenv("OPENAI_API_KEY", "openai-test")
    monkeypatch.setenv("NVIDIA_NEMOTRON_API_KEY", "nvidia-test")
    container = make_async_container(AnalysisProvider())
    try:
        assert isinstance(await container.get(ILLMProvider), OpenAINemotronProvider)
    finally:
        await container.close()
