"""Abstract interface for bad-word maskers."""

from abc import ABC, abstractmethod


class IBadWordMasker(ABC):
    """Abstract interface for masking offensive words in chat messages.

    Implementations may use per-language regex lists, an LLM-based
    fallback, or a combination of both.
    """

    @abstractmethod
    async def mask(self, text: str, language: str = "en") -> str:
        """Return the given text with offensive words masked.

        Args:
            text: Message text to mask.
            language: Language hint, typically ``"en"``, ``"ru"``,
                ``"pl"``, or ``"ukr"``. Defaults to ``"en"``.

        Returns:
            Masked text safe for rendering to students.
        """


BadWordMasker = IBadWordMasker
