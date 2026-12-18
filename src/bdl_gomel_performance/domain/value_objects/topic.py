"""Topic value object for chat message analysis."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Topic:
    """Immutable value object representing a conversation topic.

    Attributes:
        name: Topic name or keyword, e.g. ``"gaming"`` or ``"giveaway"``.
        relevance: Relevance weight in ``[0.0, 1.0]``, where higher means
            the topic is more dominant in the analyzed text.
    """

    name: str
    relevance: float

    def __post_init__(self) -> None:
        """Validate topic name and relevance after initialization."""
        if not self.name:
            msg = "topic name must not be empty"
            raise ValueError(msg)
        if not 0.0 <= self.relevance <= 1.0:
            msg = f"topic relevance must be in [0.0, 1.0], got {self.relevance}"
            raise ValueError(msg)
