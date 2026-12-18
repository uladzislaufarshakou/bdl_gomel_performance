"""Analysis result domain entity."""

from dataclasses import dataclass
from datetime import UTC, datetime
from uuid import UUID, uuid4

from bdl_gomel_performance.domain.value_objects.topic import Topic
from bdl_gomel_performance.domain.value_objects.toxicity_level import ToxicityLevel


@dataclass(slots=True)
class AnalysisResult:
    """Domain entity representing the AI analysis of a chat message.

    Attributes:
        result_id: Unique identifier of the analysis result.
        message_id: Identifier of the analyzed :class:`ChatMessage`.
        toxicity_level: Categorical toxicity level.
        toxicity_score: Raw toxicity score in ``[0.0, 1.0]``.
        topics: Topics extracted from the analyzed message.
        analyzed_at: Moment the analysis was completed (UTC).
        provider: Name of the LLM provider that produced the analysis.
    """

    result_id: UUID
    message_id: UUID
    toxicity_level: ToxicityLevel
    toxicity_score: float
    topics: tuple[Topic, ...]
    analyzed_at: datetime
    provider: str

    def __post_init__(self) -> None:
        """Validate fields after initialization."""
        if not 0.0 <= self.toxicity_score <= 1.0:
            msg = f"toxicity score must be in [0.0, 1.0], got {self.toxicity_score}"
            raise ValueError(msg)
        if not self.provider:
            msg = "provider must not be empty"
            raise ValueError(msg)

    @classmethod
    def create(
        cls,
        message_id: UUID,
        toxicity_level: ToxicityLevel,
        toxicity_score: float,
        topics: tuple[Topic, ...],
        analyzed_at: datetime | None = None,
        provider: str = "unknown",
    ) -> AnalysisResult:
        """Factory method creating a new analysis result.

        Args:
            message_id: Identifier of the analyzed chat message.
            toxicity_level: Categorical toxicity level.
            toxicity_score: Raw toxicity score in ``[0.0, 1.0]``.
            topics: Topics extracted from the analyzed message.
            analyzed_at: Moment the analysis was completed (UTC).
                Defaults to the current time.
            provider: Name of the LLM provider that produced the analysis.

        Returns:
            A new :class:`AnalysisResult` instance.
        """
        return cls(
            result_id=uuid4(),
            message_id=message_id,
            toxicity_level=toxicity_level,
            toxicity_score=toxicity_score,
            topics=topics,
            analyzed_at=analyzed_at or datetime.now(tz=UTC),
            provider=provider,
        )
