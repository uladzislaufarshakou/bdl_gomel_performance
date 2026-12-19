"""Twitch ingestion settings loaded from environment variables."""

import re

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class TwitchSettings(BaseSettings):
    """Twitch application credentials and the channel to follow.

    Reads and validates ``TWITCH_*`` variables through :mod:`pydantic-settings`.
    See ``.env.example`` for the variable names.

    Attributes:
        client_id: Twitch developer application Client ID.
        oauth_token: User access token with the ``user:read:chat`` scope.
        channel: Twitch channel to join. Defaults to ``bdl_gomel``.
    """

    model_config = SettingsConfigDict(env_prefix="TWITCH_", hide_input_in_errors=True)

    client_id: str = Field(min_length=1)
    oauth_token: SecretStr
    channel: str = Field(default="bdl_gomel", min_length=1)

    @field_validator("oauth_token")
    @classmethod
    def _validate_oauth_token(cls, value: SecretStr) -> SecretStr:
        """Validate the token format before it is used in HTTP headers.

        Args:
            value: Token from the settings input.

        Returns:
            The user access token as a masked secret.

        Raises:
            ValueError: If the input cannot be used as a bearer token.
        """
        token = value.get_secret_value()
        if token.lower().startswith("oauth:"):
            token = token[len("oauth:") :]
        if not re.fullmatch(r"[A-Za-z0-9._~+/-]+=*", token):
            msg = "TWITCH_OAUTH_TOKEN must contain a Twitch user access token"
            raise ValueError(msg)
        return SecretStr(token)
