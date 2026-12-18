"""Pytest configuration shared by all tests."""

import logging

import pytest


@pytest.fixture(autouse=True)
def _reset_logging(caplog: pytest.LogCaptureFixture) -> None:
    """Reset the root logging level after each test to avoid leakage."""
    yield
    logging.getLogger().setLevel(logging.WARNING)
