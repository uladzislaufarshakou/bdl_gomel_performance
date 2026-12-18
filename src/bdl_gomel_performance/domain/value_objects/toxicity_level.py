"""Toxicity level value object for chat messages."""

from dataclasses import dataclass
from typing import Self


@dataclass(frozen=True, slots=True)
class ToxicityLevel:
    """Immutable value object describing a chat message toxicity level.

    Attributes:
        level: Human-readable level name, one of ``"safe"``, ``"low"``,
            ``"medium"``, ``"high"``, ``"critical"``.
        score: Representative toxicity score for this level, in ``[0.0, 1.0]``.

    Class attributes:
        SAFE: Toxicity level with score ``0.0``.
        LOW: Toxicity level with score ``0.25``.
        MEDIUM: Toxicity level with score ``0.5``.
        HIGH: Toxicity level with score ``0.75``.
        CRITICAL: Toxicity level with score ``1.0``.
    """

    level: str
    score: float

    def __post_init__(self) -> None:
        """Validate level and score after initialization."""
        if not self.level:
            msg = "toxicity level must not be empty"
            raise ValueError(msg)
        self._validate_score(self.score)

    @classmethod
    def from_score(cls, score: float) -> Self:
        """Map a raw toxicity score to the matching toxicity level.

        Args:
            score: Raw toxicity score in ``[0.0, 1.0]``.

        Returns:
            The :class:`ToxicityLevel` matching the score.
        """
        cls._validate_score(score)
        if score < 0.25:
            return cls.SAFE
        if score < 0.5:
            return cls.LOW
        if score < 0.75:
            return cls.MEDIUM
        if score < 1.0:
            return cls.HIGH
        return cls.CRITICAL

    @staticmethod
    def _validate_score(score: float) -> None:
        if not 0.0 <= score <= 1.0:
            msg = f"toxicity score must be in [0.0, 1.0], got {score}"
            raise ValueError(msg)


ToxicityLevel.SAFE = ToxicityLevel("safe", 0.0)
ToxicityLevel.LOW = ToxicityLevel("low", 0.25)
ToxicityLevel.MEDIUM = ToxicityLevel("medium", 0.5)
ToxicityLevel.HIGH = ToxicityLevel("high", 0.75)
ToxicityLevel.CRITICAL = ToxicityLevel("critical", 1.0)
