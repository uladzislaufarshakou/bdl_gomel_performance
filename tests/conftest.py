"""Pytest configuration shared by all tests."""

import logging
from pathlib import Path
from unittest.mock import Mock

import pytest
from structlog.typing import FilteringBoundLogger

from bdl_gomel_performance.infrastructure.llm import LLMSettings


@pytest.fixture
def logger() -> Mock:
    """Provide an isolated logger for tests that construct components directly."""
    return Mock(spec=FilteringBoundLogger)


@pytest.fixture
def isolate_llm_settings(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Keep local settings and credentials out of mocked LLM tests."""
    monkeypatch.chdir(tmp_path)
    for field in LLMSettings.model_fields:
        monkeypatch.delenv(field.upper(), raising=False)


@pytest.fixture(autouse=True)
def _reset_logging(caplog: pytest.LogCaptureFixture) -> None:
    """Reset the root logging level after each test to avoid leakage."""
    yield
    logging.getLogger().setLevel(logging.WARNING)
