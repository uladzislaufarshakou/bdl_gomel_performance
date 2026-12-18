"""Chat message domain entity."""

from dataclasses import dataclass, field
from datetime import UTC, datetime
from uuid import UUID, uuid4

from bdl_gomel_performance.domain.value_objects.topic import Topic


@dataclass(slots=True)
class ChatMessage:
    """Domain entity representing a single Twitch chat message.

    Attributes:
        message_id: Unique identifier of the message.
        streamer: Twitch channel name the message was sent to.
        author: Twitch username of the message author.
        content: Raw message text as received from Twitch IRC.
        sent_at: Moment the message was sent on Twitch (UTC).
        received_at: Moment the message was received by the system (UTC).
        masked_content: Profanity-masked version of :attr:`content`, or
            ``None`` if masking has not been applied yet.
        toxicity_score: Toxicity score in ``[0.0, 1.0]`` produced by an
            LLM provider, or ``None`` if the message has not been analyzed yet.
        topics: Conversation topics extracted from the message.
    """

    message_id: UUID
    streamer: str
    author: str
    content: str
    sent_at: datetime
    received_at: datetime
    masked_content: str | None = None
    toxicity_score: float | None = None
    topics: tuple[Topic, ...] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        """Validate required fields after initialization."""
        if not self.streamer:
            msg = "streamer must not be empty"
            raise ValueError(msg)
        if not self.author:
            msg = "author must not be empty"
            raise ValueError(msg)
        if not self.content:
            msg = "content must not be empty"
            raise ValueError(msg)

    @classmethod
    def create(
        cls,
        streamer: str,
        author: str,
        content: str,
        sent_at: datetime | None = None,
        received_at: datetime | None = None,
        message_id: UUID | None = None,
    ) -> ChatMessage:
        """Factory method creating a new chat message.

        Args:
            streamer: Twitch channel name the message was sent to.
            author: Twitch username of the message author.
            content: Raw message text as received from Twitch IRC.
            sent_at: Moment the message was sent on Twitch (UTC).
                Defaults to the current time.
            received_at: Moment the message was received (UTC).
                Defaults to the current time.
            message_id: Explicit message identifier. Defaults to a new UUID4.

        Returns:
            A new :class:`ChatMessage` instance.
        """
        now = datetime.now(tz=UTC)
        return cls(
            message_id=message_id or uuid4(),
            streamer=streamer,
            author=author,
            content=content,
            sent_at=sent_at or now,
            received_at=received_at or now,
        )
