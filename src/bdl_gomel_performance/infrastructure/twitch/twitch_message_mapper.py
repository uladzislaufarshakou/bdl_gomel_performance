"""Map Twitch IRC PRIVMSG lines to domain messages."""

import re
from datetime import UTC, datetime, timedelta
from typing import ClassVar
from uuid import UUID

from bdl_gomel_performance.domain.entities.chat_message import ChatMessage


class TwitchMessageMapper:
    """Extract the chat text, channel, author, and optional IRC metadata."""

    _PRIVMSG: ClassVar[re.Pattern[str]] = re.compile(
        r"(?:@(?P<tags>[^ ]+) )?:(?P<author>[^! ]+)![^ ]+"
        r" PRIVMSG #(?P<streamer>[^ ]+) :(?P<content>.+)"
    )
    _EPOCH: ClassVar[datetime] = datetime(1970, 1, 1, tzinfo=UTC)

    def map(self, line: str) -> ChatMessage | None:
        """Map one IRC chat line into a domain message.

        Args:
            line: IRC protocol line with optional Twitch tags.

        Returns:
            A chat message, or None for lines without chat text.
        """
        match = self._PRIVMSG.fullmatch(line)
        if match is None:
            return None

        metadata = dict(
            tag.split("=", 1) for tag in (match["tags"] or "").split(";") if "=" in tag
        )
        return ChatMessage.create(
            streamer=match["streamer"].lower(),
            author=match["author"],
            content=match["content"],
            sent_at=self._sent_at(metadata.get("tmi-sent-ts", "")),
            message_id=self._message_id(metadata.get("id", "")),
        )

    @classmethod
    def _sent_at(cls, timestamp: str) -> datetime | None:
        """Parse Twitch's millisecond timestamp when present."""
        try:
            return cls._EPOCH + timedelta(milliseconds=int(timestamp))
        except ValueError, OverflowError:
            return None

    @staticmethod
    def _message_id(message_id: str) -> UUID | None:
        """Use Twitch's UUID when supplied so duplicate messages can be skipped."""
        try:
            return UUID(message_id)
        except ValueError:
            return None
