"""Language model provider for OpenAI-compatible servers."""

import httpx

from .chat_completion_client import ChatCompletionClient
from .chat_completion_provider import ChatCompletionProvider
from .llm_settings import LLMSettings


class OpenAICompatibleProvider(ChatCompletionProvider):
    """Run all operations against one OpenAI-compatible model."""

    def __init__(self, client: httpx.AsyncClient, settings: LLMSettings) -> None:
        """Configure the endpoint, model, and optional bearer token."""
        if settings.openai_compatible_model is None:
            raise ValueError("OPENAI_COMPATIBLE_MODEL is required")
        super().__init__(
            ChatCompletionClient(
                client,
                settings.openai_compatible_base_url,
                settings.openai_compatible_model,
                settings.openai_compatible_api_key,
            )
        )
