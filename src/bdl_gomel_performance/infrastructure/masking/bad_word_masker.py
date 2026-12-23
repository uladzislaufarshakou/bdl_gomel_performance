"""Combine deterministic masking with AI moderation."""

from bdl_gomel_performance.domain import IBadWordMasker

from .ai_masker import AIMasker
from .regex_masker import RegexMasker


class BadWordMaskerImpl(IBadWordMasker):
    """Apply local redactions before asking the AI to catch remaining offenses."""

    def __init__(self, regex_masker: RegexMasker, ai_masker: AIMasker) -> None:
        """Use the supplied deterministic and AI maskers in that order."""
        self._regex_masker = regex_masker
        self._ai_masker = ai_masker

    async def mask(self, text: str, language: str = "en") -> str:
        """Return the redacted text after both stages."""
        locally_masked = await self._regex_masker.mask(text, language)
        if not locally_masked.strip("* \t\r\n"):
            return locally_masked
        return await self._ai_masker.mask(locally_masked, language)

    async def mask_batch(
        self, texts: tuple[str, ...], language: str = "en"
    ) -> tuple[str, ...]:
        """Redact locally and send messages with remaining text to the model."""
        results = [await self._regex_masker.mask(text, language) for text in texts]
        pending = [
            index for index, text in enumerate(results) if text.strip("* \t\r\n")
        ]
        if pending:
            checked = await self._ai_masker.mask_batch(
                tuple(results[index] for index in pending), language
            )
            for index, masked in zip(pending, checked, strict=True):
                results[index] = masked
        return tuple(results)
