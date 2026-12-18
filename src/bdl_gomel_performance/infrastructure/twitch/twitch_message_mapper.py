"""Maps raw Twitch IRC messages to :class:`ChatMessage` domain entities."""

import re
from datetime import UTC, datetime

from bdl_gomel_performance.domain.entities.chat_message import ChatMessage

_PRIVMSG_RE = re.compile(
    r":(?P<author>[^!]+)![^@]+@[^ ]+ PRIVMSG #(?P<channel>[^ ]+) :(?P<content>.*)"
)
_SENT_TS_RE = re.compile(r"tmi-sent-ts=(?P<ts>\d+)")


class TwitchMessageMapper:
    """Maps raw Twitch IRC PRIVMSG lines to :class:`ChatMessage` entities.

    Parses IRCv3 tags (notably ``tmi-sent-ts`` for the send timestamp) and
    the PRIVMSG prefix to extract the streamer channel, author, content, and
    send time. Non-PRIVMSG lines (e.g. PING, JOIN confirmations) return
    ``None``.
    """

    def map(self, raw_message: str, streamer: str) -> ChatMessage | None:
        """Map a raw IRC line to a chat message.

        Args:
            raw_message: Raw IRC line received from Twitch.
            streamer: Twitch channel name the message was sent to.

        Returns:
            A :class:`ChatMessage` if the line is a PRIVMSG, otherwise
            ``None``.
        """
        if "PRIVMSG" not in raw_message:
            return None

        match = _PRIVMSG_RE.search(raw_message)
        if match is None:
            return None

        author = match.group("author")
        content = match.group("content")
        if not author or not content:
            return None

        sent_at = self._extract_sent_at(raw_message)

        return ChatMessage.create(
            streamer=streamer,
            author=author,
            content=content,
            sent_at=sent_at,
        )

    @staticmethod
    def _extract_sent_at(raw_message: str) -> datetime:
        """Extract the message send timestamp from IRCv3 tags.

        Falls back to the current UTC time when the ``tmi-sent-ts`` tag is
        absent or unparseable.
        """
        match = _SENT_TS_RE.search(raw_message)
        if match is None:
            return datetime.now(tz=UTC)
        try:
            millis = int(match.group("ts"))
        except ValueError:
            return datetime.now(tz=UTC)
        return datetime.fromtimestamp(millis / 1000.0, tz=UTC)
