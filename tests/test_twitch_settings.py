"""Tests for :mod:`bdl_gomel_performance.infrastructure.twitch.twitch_settings`."""

import pytest
from pydantic import ValidationError

from bdl_gomel_performance.infrastructure.twitch.twitch_settings import TwitchSettings


def test_settings_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """TwitchSettings loads credentials from TWITCH_* environment variables."""
    monkeypatch.setenv("TWITCH_CLIENT_ID", "cid123")
    monkeypatch.setenv("TWITCH_OAUTH_TOKEN", "oauth:tok456")
    monkeypatch.setenv("TWITCH_CHANNEL", "my_streamer")
    monkeypatch.setenv("TWITCH_HOST", "irc.twitch.tv")
    monkeypatch.setenv("TWITCH_PORT", "6667")

    settings = TwitchSettings()

    assert settings.client_id == "cid123"
    assert settings.oauth_token == "oauth:tok456"
    assert settings.channel == "my_streamer"
    assert settings.host == "irc.twitch.tv"
    assert settings.port == 6667


def test_settings_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    """TwitchSettings applies defaults for optional fields."""
    monkeypatch.setenv("TWITCH_CLIENT_ID", "cid")
    monkeypatch.setenv("TWITCH_OAUTH_TOKEN", "oauth:tok")

    settings = TwitchSettings()

    assert settings.channel == "bdl_gomel"
    assert settings.host == "irc.twitch.tv"
    assert settings.port == 6667


def test_settings_missing_required_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    """TwitchSettings raises when required credentials are absent."""
    monkeypatch.delenv("TWITCH_CLIENT_ID", raising=False)
    monkeypatch.delenv("TWITCH_OAUTH_TOKEN", raising=False)

    with pytest.raises(ValidationError):
        TwitchSettings()


def test_to_auth_builds_twitch_auth(monkeypatch: pytest.MonkeyPatch) -> None:
    """to_auth builds a TwitchAuth from the settings."""
    monkeypatch.setenv("TWITCH_CLIENT_ID", "cid")
    monkeypatch.setenv("TWITCH_OAUTH_TOKEN", "oauth:tok")
    monkeypatch.setenv("TWITCH_CHANNEL", "streamer1")

    settings = TwitchSettings()
    auth = settings.to_auth(nick="mybot")

    assert auth.client_id == "cid"
    assert auth.oauth_token == "oauth:tok"
    assert auth.nick == "mybot"


def test_env_prefix_is_twitch() -> None:
    """TwitchSettings uses the TWITCH_ env prefix."""
    assert TwitchSettings.model_config["env_prefix"] == "TWITCH_"
