"""Abstract interface for pluggable LLM providers."""

from abc import ABC, abstractmethod

from ..value_objects import Topic
from .llm_provider_error import LLMProviderError


class ILLMProvider(ABC):
    """Abstract interface for pluggable LLM providers.

    Implementations wrap the OpenAI API, the Nvidia Nemotron API, or any
    OpenAI-compatible endpoint. The application layer depends on this
    interface only.
    """

    @abstractmethod
    async def analyze_toxicity(self, text: str) -> float:
        """Analyze the toxicity of the given text.

        Args:
            text: Message text to analyze.

        Returns:
            Toxicity score in ``[0.0, 1.0]``, where 0.0 is safe and
            1.0 is highly toxic.
        """

    @abstractmethod
    async def extract_topics(self, text: str) -> tuple[Topic, ...]:
        """Extract conversation topics from the given text.

        Args:
            text: Message text to analyze.

        Returns:
            Tuple of :class:`Topic` value objects, ordered by relevance.
        """

    @abstractmethod
    async def mask_bad_words(self, text: str, language: str = "en") -> str:
        """Return the given text with offensive words masked.

        Args:
            text: Message text to mask.
            language: Language code of the text, one of ``"en"``,
                ``"ru"``, ``"pl"``, ``"ukr"``. Defaults to ``"en"``.

        Returns:
            Masked text safe for rendering to students.
        """

    async def mask_bad_words_batch(
        self, texts: tuple[str, ...], language: str = "en"
    ) -> tuple[str | None, ...]:
        """Return a redaction per input or None for a message that failed verification."""
        results: list[str | None] = []
        for text in texts:
            try:
                results.append(await self.mask_bad_words(text, language))
            except LLMProviderError:
                results.append(None)
        return tuple(results)


LLMProvider = ILLMProvider
