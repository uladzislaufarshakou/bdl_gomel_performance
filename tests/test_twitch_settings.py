"""Tests for :mod:`bdl_gomel_performance.infrastructure.twitch.twitch_settings`."""

import pytest
from pydantic import ValidationError

from bdl_gomel_performance.infrastructure.twitch.twitch_settings import TwitchSettings


def test_settings_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """TwitchSettings loads credentials from TWITCH_* environment variables."""
    monkeypatch.setenv("TWITCH_CLIENT_ID", "cid123")
    monkeypatch.setenv("TWITCH_OAUTH_TOKEN", "oauth:tok456")
    monkeypatch.setenv("TWITCH_NICK", "mybot")
    monkeypatch.setenv("TWITCH_CHANNEL", "my_streamer")
    monkeypatch.setenv("TWITCH_HOST", "irc.twitch.tv")
    monkeypatch.setenv("TWITCH_PORT", "6667")

    settings = TwitchSettings()

    assert settings.client_id == "cid123"
    assert settings.oauth_token.get_secret_value() == "oauth:tok456"
    assert "tok456" not in repr(settings)
    assert "tok456" not in settings.model_dump_json()
    assert settings.nick == "mybot"
    assert settings.channel == "my_streamer"
    assert settings.host == "irc.twitch.tv"
    assert settings.port == 6667


def test_settings_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    """TwitchSettings applies defaults for optional fields."""
    monkeypatch.setenv("TWITCH_CLIENT_ID", "cid")
    monkeypatch.setenv("TWITCH_OAUTH_TOKEN", "oauth:tok")
    monkeypatch.delenv("TWITCH_NICK", raising=False)
    monkeypatch.delenv("TWITCH_CHANNEL", raising=False)
    monkeypatch.delenv("TWITCH_HOST", raising=False)
    monkeypatch.delenv("TWITCH_PORT", raising=False)

    settings = TwitchSettings()

    assert settings.nick == "bdl_gomel_bot"
    assert settings.channel == "bdl_gomel"
    assert settings.host == "irc.twitch.tv"
    assert settings.port == 6667


def test_settings_missing_required_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    """TwitchSettings raises when required credentials are absent."""
    monkeypatch.delenv("TWITCH_CLIENT_ID", raising=False)
    monkeypatch.delenv("TWITCH_OAUTH_TOKEN", raising=False)

    with pytest.raises(ValidationError):
        TwitchSettings()


@pytest.mark.parametrize(
    ("name", "value", "field"),
    [
        ("TWITCH_CLIENT_ID", "", "client_id"),
        ("TWITCH_OAUTH_TOKEN", "", "oauth_token"),
        ("TWITCH_OAUTH_TOKEN", "oauth:", "oauth_token"),
        ("TWITCH_OAUTH_TOKEN", "unprefixed-token", "oauth_token"),
        ("TWITCH_NICK", "", "nick"),
    ],
)
def test_invalid_credentials_raise(
    monkeypatch: pytest.MonkeyPatch, name: str, value: str, field: str
) -> None:
    """Settings reject invalid credentials and redact rejected token inputs."""
    monkeypatch.setenv("TWITCH_CLIENT_ID", "cid")
    monkeypatch.setenv("TWITCH_OAUTH_TOKEN", "oauth:tok")
    monkeypatch.setenv("TWITCH_NICK", "mybot")
    monkeypatch.setenv(name, value)

    with pytest.raises(ValidationError) as error:
        TwitchSettings()

    assert error.value.errors(include_input=False)[0]["loc"] == (field,)
    assert "unprefixed-token" not in str(error.value)
