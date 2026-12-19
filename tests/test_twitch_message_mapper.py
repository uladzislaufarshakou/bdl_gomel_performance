"""Tests for converting Twitch EventSub events into domain messages."""

from datetime import UTC, datetime
from typing import Any

import pytest

from bdl_gomel_performance.infrastructure.twitch.twitch_message_mapper import (
    TwitchMessageMapper,
)


@pytest.fixture
def notification() -> dict[str, Any]:
    """Return a representative EventSub chat notification."""
    return {
        "metadata": {
            "subscription_type": "channel.chat.message",
            "message_timestamp": "2025-01-02T03:04:05.123456789Z",
        },
        "payload": {
            "event": {
                "broadcaster_user_login": "streamer",
                "chatter_user_login": "viewer",
                "message": {"text": "hello"},
            }
        },
    }


def test_maps_chat_notification(notification: dict[str, Any]) -> None:
    """Map chat text, channel login, author login, and the EventSub timestamp."""
    message = TwitchMessageMapper().map(notification)
    assert message is not None
    assert (message.streamer, message.author, message.content) == (
        "streamer",
        "viewer",
        "hello",
    )
    assert message.sent_at == datetime(2025, 1, 2, 3, 4, 5, 123456, tzinfo=UTC)


def test_skips_other_notification_types(notification: dict[str, Any]) -> None:
    """Ignore notifications for other subscriptions."""
    notification["metadata"]["subscription_type"] = "channel.follow"
    assert TwitchMessageMapper().map(notification) is None


def test_skips_malformed_notification(notification: dict[str, Any]) -> None:
    """Ignore data missing a required event field."""
    del notification["payload"]["event"]["message"]
    assert TwitchMessageMapper().map(notification) is None


def test_skips_empty_chat_message(notification: dict[str, Any]) -> None:
    """Ignore events that carry no chat text."""
    notification["payload"]["event"]["message"]["text"] = ""
    assert TwitchMessageMapper().map(notification) is None
