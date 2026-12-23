"""Coordinate chat analysis and profanity masking."""

from asyncio import TaskGroup
from dataclasses import replace

from bdl_gomel_performance.domain import (
    AnalysisResult,
    ChatMessage,
    IBadWordMasker,
    ILLMProvider,
    ToxicityLevel,
)


class AnalysisService:
    """Produce an enriched chat message and a corresponding analysis run."""

    def __init__(self, provider: ILLMProvider, masker: IBadWordMasker) -> None:
        """Use the injected language model provider and masking service."""
        self._provider = provider
        self._masker = masker

    async def analyze(
        self, message: ChatMessage, language: str = "en"
    ) -> tuple[ChatMessage, AnalysisResult]:
        """Analyze the original chat and return an enriched copy and run record."""
        async with TaskGroup() as tasks:
            toxicity = tasks.create_task(
                self._provider.analyze_toxicity(message.content)
            )
            topics = tasks.create_task(self._provider.extract_topics(message.content))
            masked = tasks.create_task(self._masker.mask(message.content, language))

        score = toxicity.result()
        extracted_topics = topics.result()
        result = AnalysisResult.create(
            message_id=message.message_id,
            toxicity_level=ToxicityLevel.from_score(score),
            toxicity_score=score,
            topics=extracted_topics,
            provider=type(self._provider).__name__,
        )
        return (
            replace(
                message,
                masked_content=masked.result(),
                toxicity_score=score,
                topics=extracted_topics,
            ),
            result,
        )
