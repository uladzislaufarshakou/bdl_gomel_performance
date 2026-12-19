"""Tests for environment-backed Twitch EventSub settings."""

import pytest
from pydantic import ValidationError

from bdl_gomel_performance.infrastructure.twitch.twitch_settings import TwitchSettings


def test_settings_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """Load channel and credentials while keeping the user token masked."""
    monkeypatch.setenv("TWITCH_CLIENT_ID", "cid123")
    monkeypatch.setenv("TWITCH_OAUTH_TOKEN", "tok456")
    monkeypatch.setenv("TWITCH_CHANNEL", "my_streamer")

    settings = TwitchSettings()

    assert settings.client_id == "cid123"
    assert settings.oauth_token.get_secret_value() == "tok456"
    assert "tok456" not in repr(settings)
    assert "tok456" not in settings.model_dump_json()
    assert settings.channel == "my_streamer"


def test_settings_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    """Use the default channel if a channel login is absent."""
    monkeypatch.setenv("TWITCH_CLIENT_ID", "cid")
    monkeypatch.setenv("TWITCH_OAUTH_TOKEN", "tok")
    monkeypatch.delenv("TWITCH_CHANNEL", raising=False)
    assert TwitchSettings().channel == "bdl_gomel"


def test_accepts_legacy_token_prefix(monkeypatch: pytest.MonkeyPatch) -> None:
    """Normalize an existing prefixed token to its bearer value."""
    monkeypatch.setenv("TWITCH_CLIENT_ID", "cid")
    monkeypatch.setenv("TWITCH_OAUTH_TOKEN", "oauth:tok")
    assert TwitchSettings().oauth_token.get_secret_value() == "tok"


def test_settings_missing_required_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    """Require the Twitch app Client ID and access token."""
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
        ("TWITCH_OAUTH_TOKEN", "invalid private token", "oauth_token"),
        ("TWITCH_CHANNEL", "", "channel"),
    ],
)
def test_invalid_settings_raise(
    monkeypatch: pytest.MonkeyPatch, name: str, value: str, field: str
) -> None:
    """Reject invalid inputs and keep the values out of the error message."""
    monkeypatch.setenv("TWITCH_CLIENT_ID", "cid")
    monkeypatch.setenv("TWITCH_OAUTH_TOKEN", "tok")
    monkeypatch.setenv("TWITCH_CHANNEL", "streamer")
    monkeypatch.setenv(name, value)

    with pytest.raises(ValidationError) as error:
        TwitchSettings()

    assert error.value.errors(include_input=False)[0]["loc"] == (field,)
    assert "invalid private token" not in str(error.value)
