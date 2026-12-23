"""Redact offensive spans identified by the language model."""

import asyncio

from bdl_gomel_performance.domain import IBadWordMasker, ILLMProvider, LLMProviderError

_HIDDEN_MESSAGE = "[message hidden]"


class AIMasker(IBadWordMasker):
    """Accept only redactions of the exact source text from the model."""

    def __init__(self, provider: ILLMProvider) -> None:
        """Use the configured provider to identify offensive language."""
        self._provider = provider

    async def mask(self, text: str, language: str = "en") -> str:
        """Mask additional offenses or hide the message when moderation fails."""
        if not text.strip():
            return text
        try:
            masked = await self._provider.mask_bad_words(text, language)
        except LLMProviderError:
            return _HIDDEN_MESSAGE
        return masked if self._is_redaction(text, masked) else _HIDDEN_MESSAGE

    async def mask_batch(
        self, texts: tuple[str, ...], language: str = "en"
    ) -> tuple[str, ...]:
        """Retry unverified messages once and hide any that still fail."""
        results = list(await self._check_batch(texts, language))
        missing = [index for index, result in enumerate(results) if result is None]
        if missing:
            await asyncio.sleep(0.5)
            retry = await self._check_batch(
                tuple(texts[index] for index in missing), language
            )
            for index, result in zip(missing, retry, strict=True):
                results[index] = result
        return tuple(
            result if result is not None else _HIDDEN_MESSAGE for result in results
        )

    async def _check_batch(
        self, texts: tuple[str, ...], language: str
    ) -> tuple[str | None, ...]:
        """Keep only results that preserve the source text outside redacted spans."""
        try:
            results = await self._provider.mask_bad_words_batch(texts, language)
        except LLMProviderError:
            return (None,) * len(texts)
        if len(results) != len(texts):
            return (None,) * len(texts)
        return tuple(
            masked if masked is not None and self._is_redaction(text, masked) else None
            for text, masked in zip(texts, results, strict=True)
        )

    @staticmethod
    def _is_redaction(text: str, masked: str) -> bool:
        """Accept only asterisks in place of original characters."""
        return len(masked) == len(text) and all(
            after == "*" or after == before
            for before, after in zip(text, masked, strict=True)
        )
