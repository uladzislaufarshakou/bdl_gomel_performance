"""Redact offensive spans identified by the language model."""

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
        if len(masked) != len(text) or any(
            after != "*" and after != before
            for before, after in zip(text, masked, strict=True)
        ):
            return _HIDDEN_MESSAGE
        return masked
