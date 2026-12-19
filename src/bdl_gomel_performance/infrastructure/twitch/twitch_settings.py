"""Twitch ingestion settings loaded from environment variables."""

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class TwitchSettings(BaseSettings):
    """Twitch credentials and connection settings from the environment.

    Reads and validates ``TWITCH_*`` variables through :mod:`pydantic-settings`.
    See ``.env.example`` for the variable names.

    Attributes:
        client_id: Twitch developer application Client ID.
        oauth_token: Bot OAuth token (prefixed with ``oauth:``).
        nick: Twitch username for the account that owns the OAuth token.
        channel: Twitch channel to join. Defaults to ``bdl_gomel``.
        host: IRC server hostname. Defaults to ``irc.twitch.tv``.
        port: IRC server port. Defaults to ``6667``.
    """

    model_config = SettingsConfigDict(env_prefix="TWITCH_", hide_input_in_errors=True)

    client_id: str = Field(min_length=1)
    oauth_token: SecretStr
    nick: str = Field(default="bdl_gomel_bot", min_length=1)
    channel: str = "bdl_gomel"
    host: str = "irc.twitch.tv"
    port: int = 6667

    @field_validator("oauth_token")
    @classmethod
    def _validate_oauth_token(cls, value: SecretStr) -> SecretStr:
        """Check that the secret contains a prefixed IRC OAuth token.

        Args:
            value: Token from the settings input.

        Returns:
            The validated secret.

        Raises:
            ValueError: If the prefix or token is missing.
        """
        prefix, _, token = value.get_secret_value().partition(":")
        if prefix.lower() != "oauth" or not token:
            msg = "oauth_token must start with 'oauth:' and include a token"
            raise ValueError(msg)
        return value
