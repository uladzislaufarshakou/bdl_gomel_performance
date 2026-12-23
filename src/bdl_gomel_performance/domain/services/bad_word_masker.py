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

    async def mask_batch(
        self, texts: tuple[str, ...], language: str = "en"
    ) -> tuple[str, ...]:
        """Return one masked result per message in input order."""
        masked = [await self.mask(text, language) for text in texts]
        return tuple(masked)


BadWordMasker = IBadWordMasker
