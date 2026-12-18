"""Twitch authentication credentials handling."""

from dataclasses import dataclass


@dataclass(slots=True)
class TwitchAuth:
    """Twitch API credentials for IRC chat ingestion.

    Holds the Twitch developer application Client ID and the bot OAuth
    token required to connect to Twitch IRC (``irc.twitch.tv``).

    Students must register a Twitch developer application and a bot account
    to obtain these credentials; see the setup guide in ``/docs/``.

    Attributes:
        client_id: Twitch developer application Client ID.
        oauth_token: Bot OAuth token, prefixed with ``oauth:``.
        nick: Twitch username the bot connects as.
    """

    client_id: str
    oauth_token: str
    nick: str = "bdl_gomel_bot"

    def __post_init__(self) -> None:
        """Validate credentials after initialization."""
        if not self.client_id:
            msg = "client_id must not be empty"
            raise ValueError(msg)
        if not self.oauth_token:
            msg = "oauth_token must not be empty"
            raise ValueError(msg)
        if not self.oauth_token.lower().startswith("oauth:"):
            msg = "oauth_token must be prefixed with 'oauth:'"
            raise ValueError(msg)
        if not self.nick:
            msg = "nick must not be empty"
            raise ValueError(msg)
