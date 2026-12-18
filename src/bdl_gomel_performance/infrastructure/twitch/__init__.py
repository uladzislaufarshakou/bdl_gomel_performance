"""Twitch IRC ingestion infrastructure.

Provides :class:`TwitchAuth`, :class:`TwitchClient`, and
:class:`TwitchMessageMapper` for collecting real-time chat from any Twitch
channel.
"""

from bdl_gomel_performance.infrastructure.twitch.twitch_auth import TwitchAuth
from bdl_gomel_performance.infrastructure.twitch.twitch_client import TwitchClient
from bdl_gomel_performance.infrastructure.twitch.twitch_message_mapper import (
    TwitchMessageMapper,
)

__all__: list = ["TwitchAuth", "TwitchClient", "TwitchMessageMapper"]
