"""Pytest configuration shared by all tests."""

import logging
from unittest.mock import Mock

import pytest
from structlog.typing import FilteringBoundLogger


@pytest.fixture
def logger() -> Mock:
    """Provide an isolated logger for tests that construct components directly."""
    return Mock(spec=FilteringBoundLogger)


@pytest.fixture(autouse=True)
def _reset_logging(caplog: pytest.LogCaptureFixture) -> None:
    """Reset the root logging level after each test to avoid leakage."""
    yield
    logging.getLogger().setLevel(logging.WARNING)
