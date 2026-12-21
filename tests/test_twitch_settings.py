"""Tests for environment-backed public Twitch channel settings."""

import pytest
from pydantic import ValidationError

from bdl_gomel_performance.infrastructure.twitch.twitch_settings import TwitchSettings


def test_settings_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """Load and normalize the channel login from the environment."""
    monkeypatch.setenv("TWITCH_CHANNEL", "My_Streamer")

    assert TwitchSettings().channel == "my_streamer"


def test_settings_require_a_channel(monkeypatch: pytest.MonkeyPatch) -> None:
    """Report a missing channel when the caller provides no login."""
    monkeypatch.delenv("TWITCH_CHANNEL", raising=False)

    with pytest.raises(ValidationError) as error:
        TwitchSettings()

    assert error.value.errors()[0]["loc"] == ("channel",)
    assert error.value.errors()[0]["type"] == "missing"


@pytest.mark.parametrize(
    "channel", ["", "#streamer", "twitch.tv/streamer", "abc\r\nJOIN #other"]
)
def test_settings_reject_invalid_logins(channel: str) -> None:
    """Accept only a channel login for the IRC JOIN command."""
    with pytest.raises(ValidationError):
        TwitchSettings(channel=channel)
