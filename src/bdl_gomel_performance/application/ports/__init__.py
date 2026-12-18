"""Application ports: interfaces the application layer depends on."""

from bdl_gomel_performance.application.ports.twitch_client_port import (
    TwitchClientPort,
)

__all__: list = ["TwitchClientPort"]
