"""Verify that the live preview sends only masked messages to the terminal."""

import asyncio
import json
from collections.abc import Awaitable, Callable

import httpx
import pytest

from bdl_gomel_performance.domain import ChatMessage
from bdl_gomel_performance.infrastructure.twitch import TwitchClient
from scripts import preview_chat_analysis

pytestmark = pytest.mark.usefixtures("isolate_llm_settings")


async def test_live_preview_masks_regex_and_ai_messages(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Keep reading the source and print each line only after moderation."""
    monkeypatch.setenv("OPENAI_COMPATIBLE_MODEL", "test-model")
    release_first = asyncio.Event()

    async def receive(
        client: TwitchClient, on_message: Callable[[ChatMessage], Awaitable[None]]
    ) -> None:
        for text in ("boobs and creep", "hello chat", "unavailable"):
            await on_message(ChatMessage.create(client.channel, "viewer", text))
        release_first.set()

    async def moderate(
        _transport: httpx.AsyncHTTPTransport, request: httpx.Request
    ) -> httpx.Response:
        body = json.loads(request.content)
        assert "Identify offensive" in body["messages"][0]["content"]
        text = json.loads(body["messages"][1]["content"])["text"]
        if text == "***** and creep":
            await release_first.wait()
            content = '["creep"]'
        elif text == "hello chat":
            content = "[]"
        else:
            assert text == "unavailable"
            return httpx.Response(503)
        return httpx.Response(
            200,
            json={
                "choices": [{"message": {"content": content}, "finish_reason": "stop"}]
            },
        )

    monkeypatch.setattr(TwitchClient, "run_forever", receive)
    monkeypatch.setattr(httpx.AsyncHTTPTransport, "handle_async_request", moderate)
    monkeypatch.setattr(preview_chat_analysis, "configure_logging", lambda: None)
    async with asyncio.timeout(2):
        await preview_chat_analysis._preview_twitch("demo", "en", regex_only=False)
    output = capsys.readouterr().out
    assert "#demo viewer: '***** and *****'" in output
    assert "#demo viewer: 'hello chat'" in output
    assert "#demo viewer: '[message hidden]'" in output
    assert all(word not in output for word in ("boobs", "creep", "unavailable"))
