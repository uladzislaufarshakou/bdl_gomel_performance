"""Hosted and self-hosted language model adapters."""

from .llm_settings import LLMSettings
from .openai_compatible_provider import OpenAICompatibleProvider
from .openai_nemotron_provider import OpenAINemotronProvider

__all__: list = ["LLMSettings", "OpenAICompatibleProvider", "OpenAINemotronProvider"]
