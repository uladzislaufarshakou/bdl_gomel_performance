"""Twitch ingestion settings loaded from environment variables."""

from pydantic_settings import BaseSettings, SettingsConfigDict

from bdl_gomel_performance.infrastructure.twitch.twitch_auth import TwitchAuth


class TwitchSettings(BaseSettings):
    """Twitch credentials and connection settings from the environment.

    Reads ``TWITCH_*`` variables via :mod:`pydantic-settings`, so secrets
    never need to be hard-coded (see ``.env.example``). The
    :meth:`to_auth` method builds a :class:`TwitchAuth` suitable for
    constructing a :class:`TwitchClient`.

    Attributes:
        client_id: Twitch developer application Client ID.
        oauth_token: Bot OAuth token (prefixed with ``oauth:``).
        channel: Twitch channel to join. Defaults to ``bdl_gomel``.
        host: IRC server hostname. Defaults to ``irc.twitch.tv``.
        port: IRC server port. Defaults to ``6667``.
    """

    model_config = SettingsConfigDict(env_prefix="TWITCH_")

    client_id: str
    oauth_token: str
    channel: str = "bdl_gomel"
    host: str = "irc.twitch.tv"
    port: int = 6667

    def to_auth(self, nick: str = "bdl_gomel_bot") -> TwitchAuth:
        """Build a :class:`TwitchAuth` from these settings.

        Args:
            nick: Twitch username the bot connects as.

        Returns:
            A :class:`TwitchAuth` populated from these settings.
        """
        return TwitchAuth(
            client_id=self.client_id,
            oauth_token=self.oauth_token,
            nick=nick,
        )
