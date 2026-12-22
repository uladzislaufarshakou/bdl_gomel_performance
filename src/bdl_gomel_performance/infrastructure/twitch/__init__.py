"""Twitch guest IRC ingestion infrastructure.

Provides :class:`TwitchClient`, :class:`TwitchMessageMapper`,
and :class:`TwitchSettings` for collecting real-time chat from a public Twitch
channel.
"""

from .twitch_client import TwitchClient
from .twitch_message_mapper import TwitchMessageMapper
from .twitch_settings import TwitchSettings

__all__: list = [
    "TwitchClient",
    "TwitchMessageMapper",
    "TwitchSettings",
]
