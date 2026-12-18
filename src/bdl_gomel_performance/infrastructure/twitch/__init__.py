"""Twitch IRC ingestion infrastructure.

Provides :class:`TwitchAuth`, :class:`TwitchClient`, :class:`TwitchMessageMapper`,
and :class:`TwitchSettings` for collecting real-time chat from any Twitch
channel.
"""

from bdl_gomel_performance.infrastructure.twitch.twitch_auth import TwitchAuth
from bdl_gomel_performance.infrastructure.twitch.twitch_client import TwitchClient
from bdl_gomel_performance.infrastructure.twitch.twitch_message_mapper import (
    TwitchMessageMapper,
)
from bdl_gomel_performance.infrastructure.twitch.twitch_settings import (
    TwitchSettings,
)

__all__: list = [
    "TwitchAuth",
    "TwitchClient",
    "TwitchMessageMapper",
    "TwitchSettings",
]
