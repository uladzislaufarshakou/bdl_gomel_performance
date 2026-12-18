"""Tests for :mod:`bdl_gomel_performance.infrastructure.twitch.twitch_message_mapper`."""

from datetime import UTC, datetime

from bdl_gomel_performance.domain.entities.chat_message import ChatMessage
from bdl_gomel_performance.infrastructure.twitch.twitch_message_mapper import (
    TwitchMessageMapper,
)

_PRIVMSG_WITH_TAGS = (
    "@badges=subscriber/1;color=#FF0000;display-name=CoolUser;emotes=;"
    "mod=0;subscriber=1;tmi-sent-ts=1699000000000;turbo=0;user-id=123;"
    "user-type= :cooluser!cooluser@cooluser.tmi.twitch.tv PRIVMSG #streamer1 :hello world"
)

_PRIVMSG_NO_TAGS = (
    ":cooluser!cooluser@cooluser.tmi.twitch.tv PRIVMSG #streamer1 :hello world"
)


def test_map_privmsg_with_tags() -> None:
    """A tagged PRIVMSG is mapped to a ChatMessage with author, content, and sent time."""
    mapper = TwitchMessageMapper()
    message = mapper.map(_PRIVMSG_WITH_TAGS, "streamer1")

    assert isinstance(message, ChatMessage)
    assert message.streamer == "streamer1"
    assert message.author == "cooluser"
    assert message.content == "hello world"
    assert message.sent_at == datetime.fromtimestamp(1699000000.0, tz=UTC)


def test_map_privmsg_without_tags_falls_back_to_now() -> None:
    """A PRIVMSG without tmi-sent-ts uses the current time as sent_at."""
    mapper = TwitchMessageMapper()
    before = datetime.now(tz=UTC)
    message = mapper.map(_PRIVMSG_NO_TAGS, "streamer1")
    after = datetime.now(tz=UTC)

    assert message is not None
    assert message.author == "cooluser"
    assert message.content == "hello world"
    assert before <= message.sent_at <= after


def test_map_non_privmsg_returns_none() -> None:
    """Non-PRIVMSG lines (e.g. PING) map to None."""
    mapper = TwitchMessageMapper()
    assert mapper.map("PING :tmi.twitch.tv", "streamer1") is None
    assert mapper.map(":tmi.twitch.tv 001 mybot :Welcome", "streamer1") is None


def test_map_unparseable_privmsg_returns_none() -> None:
    """A malformed PRIVMSG maps to None."""
    mapper = TwitchMessageMapper()
    assert mapper.map("PRIVMSG #streamer1", "streamer1") is None
    assert mapper.map(":nick PRIVMSG #streamer1", "streamer1") is None
