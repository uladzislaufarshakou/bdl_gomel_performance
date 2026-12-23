"""Hosted provider backed by the OpenAI and NVIDIA Nemotron APIs."""

import httpx

from .chat_completion_client import ChatCompletionClient
from .chat_completion_provider import ChatCompletionProvider
from .llm_settings import LLMSettings


class OpenAINemotronProvider(ChatCompletionProvider):
    """Use OpenAI for toxicity and masking, and Nemotron for topics."""

    def __init__(self, client: httpx.AsyncClient, settings: LLMSettings) -> None:
        """Use the configured models and separate credentials for the two APIs."""
        if not settings.openai_api_key or not settings.nvidia_nemotron_api_key:
            raise ValueError("OPENAI_API_KEY and NVIDIA_NEMOTRON_API_KEY are required")
        super().__init__(
            ChatCompletionClient(
                client,
                "https://api.openai.com/v1",
                settings.openai_model,
                settings.openai_api_key,
            ),
            topic_completion=ChatCompletionClient(
                client,
                "https://integrate.api.nvidia.com/v1",
                settings.nvidia_nemotron_model,
                settings.nvidia_nemotron_api_key,
            ),
        )
