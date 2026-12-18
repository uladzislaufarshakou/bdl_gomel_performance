"""Tests for :mod:`bdl_gomel_performance.infrastructure.twitch.twitch_auth`."""

import pytest

from bdl_gomel_performance.infrastructure.twitch.twitch_auth import TwitchAuth


def test_valid_auth() -> None:
    """TwitchAuth accepts valid credentials."""
    auth = TwitchAuth(client_id="abc123", oauth_token="oauth:def456", nick="mybot")
    assert auth.client_id == "abc123"
    assert auth.oauth_token == "oauth:def456"
    assert auth.nick == "mybot"


def test_default_nick() -> None:
    """TwitchAuth defaults the nick to ``bdl_gomel_bot``."""
    auth = TwitchAuth(client_id="abc", oauth_token="oauth:def")
    assert auth.nick == "bdl_gomel_bot"


@pytest.mark.parametrize(
    "kwargs",
    [
        {"client_id": "", "oauth_token": "oauth:def"},
        {"client_id": "abc", "oauth_token": ""},
        {"client_id": "abc", "oauth_token": "def"},
        {"client_id": "abc", "oauth_token": "oauth:", "nick": ""},
    ],
)
def test_invalid_auth_raises(kwargs: dict) -> None:
    """TwitchAuth raises :class:`ValueError` for invalid credentials."""
    with pytest.raises(ValueError):
        TwitchAuth(**kwargs)
