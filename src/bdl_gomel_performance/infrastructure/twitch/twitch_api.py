"""HTTP operations required to subscribe to Twitch chat."""

from typing import ClassVar

from aiohttp import ClientResponse, ClientSession

from bdl_gomel_performance.infrastructure.twitch.twitch_settings import TwitchSettings


class TwitchApi:
    """Validate Twitch user authorization and create an EventSub subscription."""

    _VALIDATE_URL: ClassVar[str] = "https://id.twitch.tv/oauth2/validate"
    _HELIX_URL: ClassVar[str] = "https://api.twitch.tv/helix"

    def __init__(self, settings: TwitchSettings) -> None:
        """Configure the API with the app credentials and user access token."""
        self._settings = settings

    @property
    def _headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self._settings.oauth_token.get_secret_value()}",
            "Client-Id": self._settings.client_id,
        }

    async def validate_user(self, session: ClientSession) -> str:
        """Validate the token and return the user ID authorized to read chat.

        Args:
            session: HTTP session used to call Twitch.

        Returns:
            The Twitch user ID associated with the token.

        Raises:
            ValueError: If the token is not authorized for this application.
        """
        async with session.get(
            self._VALIDATE_URL, headers=self._headers, allow_redirects=False
        ) as response:
            self._check_response(response, "validate the Twitch user token")
            token = await response.json()

        user_id = token.get("user_id")
        if not user_id or token.get("client_id") != self._settings.client_id:
            msg = "TWITCH_OAUTH_TOKEN must be a user access token for TWITCH_CLIENT_ID"
            raise ValueError(msg)
        if "user:read:chat" not in (token.get("scopes") or ()):
            msg = "TWITCH_OAUTH_TOKEN requires the user:read:chat scope"
            raise ValueError(msg)
        return user_id

    async def resolve_channel(self, session: ClientSession, channel: str) -> str:
        """Resolve the configured channel login to its Twitch user ID.

        Args:
            session: HTTP session used to call Twitch.
            channel: Twitch login of the channel to follow.

        Returns:
            The broadcaster's Twitch user ID.

        Raises:
            ValueError: If Twitch returns no account for the configured login.
        """
        async with session.get(
            f"{self._HELIX_URL}/users",
            headers=self._headers,
            params={"login": channel},
            allow_redirects=False,
        ) as response:
            self._check_response(response, "resolve the Twitch channel")
            users = (await response.json())["data"]

        if not users:
            msg = f"Twitch channel {channel!r} was not found"
            raise ValueError(msg)
        return users[0]["id"]

    async def subscribe_to_chat(
        self, session: ClientSession, session_id: str, user_id: str, channel_id: str
    ) -> None:
        """Subscribe to chat messages using the connected WebSocket session.

        Args:
            session: HTTP session used to call Twitch.
            session_id: WebSocket session ID from the EventSub welcome message.
            user_id: User ID associated with the configured access token.
            channel_id: Twitch user ID of the channel to follow.
        """
        async with session.post(
            f"{self._HELIX_URL}/eventsub/subscriptions",
            headers=self._headers,
            json={
                "type": "channel.chat.message",
                "version": "1",
                "condition": {"broadcaster_user_id": channel_id, "user_id": user_id},
                "transport": {"method": "websocket", "session_id": session_id},
            },
            allow_redirects=False,
        ) as response:
            self._check_response(response, "subscribe to Twitch chat")
            await response.read()

    @staticmethod
    def _check_response(response: ClientResponse, operation: str) -> None:
        """Raise an error without including credential-bearing request headers."""
        if 200 <= response.status < 300:
            return
        msg = f"Could not {operation}: Twitch returned HTTP {response.status}"
        if response.status in (408, 429) or response.status >= 500:
            raise ConnectionError(msg)
        raise ValueError(msg)
