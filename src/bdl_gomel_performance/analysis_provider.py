"""Dishka bindings for chat analysis and masking."""

from collections.abc import AsyncIterator

import httpx
from dishka import Provider, Scope, provide

from .application import AnalysisService
from .domain import IBadWordMasker, ILLMProvider
from .infrastructure.llm import (
    LLMSettings,
    OpenAICompatibleProvider,
    OpenAINemotronProvider,
)
from .infrastructure.masking import AIMasker, BadWordMaskerImpl, RegexMasker


class AnalysisProvider(Provider):
    """Share the analysis service, maskers, and HTTP session across a container."""

    scope = Scope.APP

    analysis = provide(AnalysisService)
    regex_masker = provide(RegexMasker)
    ai_masker = provide(AIMasker)
    masker = provide(BadWordMaskerImpl, provides=IBadWordMasker)

    @provide
    def settings(self) -> LLMSettings:
        """Load the selected provider's environment settings."""
        return LLMSettings()

    @provide
    async def http_client(
        self, settings: LLMSettings
    ) -> AsyncIterator[httpx.AsyncClient]:
        """Open an HTTP session for the lifetime of the container."""
        async with httpx.AsyncClient(timeout=settings.llm_timeout_seconds) as client:
            yield client

    @provide
    def llm(self, client: httpx.AsyncClient, settings: LLMSettings) -> ILLMProvider:
        """Select the configured language model adapter."""
        if settings.llm_provider == "openai_nemotron":
            return OpenAINemotronProvider(client, settings)
        return OpenAICompatibleProvider(client, settings)
