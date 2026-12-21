"""Tests for converting Twitch IRC chat lines into domain messages."""

from datetime import UTC, datetime
from uuid import UUID

import pytest

from bdl_gomel_performance.infrastructure.twitch.twitch_message_mapper import (
    TwitchMessageMapper,
)


def test_maps_tagged_chat() -> None:
    """Use the Twitch message ID and send timestamp when available."""
    line = (
        "@id=cc106a89-1814-919d-454c-f4f2f970aae7;tmi-sent-ts=1735787045123 "
        ":viewer!viewer@viewer.tmi.twitch.tv PRIVMSG #streamer : hello  "
    )

    message = TwitchMessageMapper().map(line)

    assert message is not None
    assert (message.streamer, message.author, message.content) == (
        "streamer",
        "viewer",
        " hello  ",
    )
    assert message.message_id == UUID("cc106a89-1814-919d-454c-f4f2f970aae7")
    assert message.sent_at == datetime(2025, 1, 2, 3, 4, 5, 123000, tzinfo=UTC)


@pytest.mark.parametrize("tags", ["", "@id=bad;tmi-sent-ts=invalid "])
def test_maps_chat_without_usable_tags(tags: str) -> None:
    """Use the domain's ID and clock defaults for untagged chat."""
    line = f"{tags}:viewer!viewer@viewer.tmi.twitch.tv PRIVMSG #streamer :hello"

    message = TwitchMessageMapper().map(line)

    assert message is not None
    assert message.content == "hello"
    assert message.message_id.version == 4
    assert message.sent_at == message.received_at


@pytest.mark.parametrize(
    "line",
    [
        ":tmi.twitch.tv ROOMSTATE #streamer",
        ":viewer!viewer@viewer.tmi.twitch.tv PRIVMSG #streamer :",
    ],
)
def test_skips_lines_without_chat_text(line: str) -> None:
    """Skip channel state and empty chat lines."""
    assert TwitchMessageMapper().map(line) is None
