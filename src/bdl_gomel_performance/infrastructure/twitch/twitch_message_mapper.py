"""Map Twitch EventSub chat notifications to domain messages."""

from datetime import datetime
from typing import Any

from bdl_gomel_performance.domain.entities.chat_message import ChatMessage


class TwitchMessageMapper:
    """Extract the chat text, channel, author, and timestamp from EventSub."""

    def map(self, frame: dict[str, Any]) -> ChatMessage | None:
        """Map a chat notification into a domain message.

        Args:
            frame: EventSub notification envelope.

        Returns:
            A chat message, or None for an unrelated or malformed notification.
        """
        try:
            metadata = frame["metadata"]
            if metadata["subscription_type"] != "channel.chat.message":
                return None
            event = frame["payload"]["event"]
            streamer = event["broadcaster_user_login"]
            author = event["chatter_user_login"]
            content = event["message"]["text"]
            sent_at = datetime.fromisoformat(metadata["message_timestamp"])
        except KeyError, TypeError, ValueError:
            return None

        if not all(
            isinstance(value, str) and value for value in (streamer, author, content)
        ):
            return None

        return ChatMessage.create(
            streamer=streamer,
            author=author,
            content=content,
            sent_at=sent_at,
        )
