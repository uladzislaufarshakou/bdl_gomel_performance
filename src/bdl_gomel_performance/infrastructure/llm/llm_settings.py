"""Environment settings for the available language model endpoints."""

from typing import Annotated, Literal

from pydantic import Field, SecretStr, StringConstraints, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

_ModelName = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class LLMSettings(BaseSettings):
    """Select an LLM provider and configure its models and credentials."""

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
        env_ignore_empty=True,
        hide_input_in_errors=True,
    )

    llm_provider: Literal["openai_nemotron", "openai_compatible"] = "openai_compatible"
    llm_timeout_seconds: Annotated[float, Field(gt=0, allow_inf_nan=False)] = 15.0
    openai_api_key: SecretStr | None = None
    openai_model: _ModelName = "gpt-4.1-mini"
    nvidia_nemotron_api_key: SecretStr | None = None
    nvidia_nemotron_model: _ModelName = "nvidia/nemotron-3.5-lightning-30b-a3b"
    openai_compatible_base_url: str = "http://localhost:8000/v1"
    openai_compatible_api_key: SecretStr | None = None
    openai_compatible_model: _ModelName | None = None

    @model_validator(mode="after")
    def validate_provider_configuration(self) -> LLMSettings:
        """Require model settings and credentials for the selected provider."""
        if self.llm_provider == "openai_nemotron":
            if not self.openai_api_key or not self.nvidia_nemotron_api_key:
                raise ValueError(
                    "OPENAI_API_KEY and NVIDIA_NEMOTRON_API_KEY are required"
                )
        elif self.openai_compatible_model is None:
            raise ValueError("OPENAI_COMPATIBLE_MODEL is required")
        return self
