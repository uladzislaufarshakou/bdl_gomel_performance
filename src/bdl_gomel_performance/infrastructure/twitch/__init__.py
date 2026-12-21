"""Twitch guest IRC ingestion infrastructure.

Provides :class:`TwitchClient`, :class:`TwitchMessageMapper`,
and :class:`TwitchSettings` for collecting real-time chat from a public Twitch
channel.
"""

from bdl_gomel_performance.infrastructure.twitch.twitch_client import TwitchClient
from bdl_gomel_performance.infrastructure.twitch.twitch_message_mapper import (
    TwitchMessageMapper,
)
from bdl_gomel_performance.infrastructure.twitch.twitch_settings import (
    TwitchSettings,
)

__all__: list = [
    "TwitchClient",
    "TwitchMessageMapper",
    "TwitchSettings",
]
