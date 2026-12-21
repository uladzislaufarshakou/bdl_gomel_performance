"""Tests for :mod:`bdl_gomel_performance.logging`."""

import json
from unittest.mock import Mock

import pytest
from dishka import Provider, Scope, make_container
from structlog.typing import FilteringBoundLogger

from bdl_gomel_performance.logging import LoggingProvider, configure_logging, get_logger


def test_injected_logger_emits_json(capsys: pytest.CaptureFixture[str]) -> None:
    """The application container provides a JSON logger."""
    configure_logging("INFO")

    container = make_container(LoggingProvider())
    try:
        logger = container.get(FilteringBoundLogger)
        assert container.get(FilteringBoundLogger) is logger
        logger.info("hello", streamer="test_channel")
    finally:
        container.close()

    captured = capsys.readouterr()
    log_line = json.loads(captured.out.strip())
    assert log_line["event"] == "hello"
    assert log_line["streamer"] == "test_channel"
    assert log_line["level"] == "info"
    assert "timestamp" in log_line


def test_logging_provider_accepts_a_mock_override(logger: Mock) -> None:
    """Test containers can substitute a mock logger for the shared provider."""
    overrides = Provider(scope=Scope.APP)
    overrides.provide(lambda: logger, provides=FilteringBoundLogger, override=True)
    container = make_container(LoggingProvider(), overrides)
    try:
        assert container.get(FilteringBoundLogger) is logger
    finally:
        container.close()


def test_get_logger_returns_bound_logger() -> None:
    """get_logger must return a structlog bound logger instance."""
    logger = get_logger("tests.some_module")
    assert logger is not None
    assert hasattr(logger, "info")
    assert hasattr(logger, "error")


def test_log_level_filters_messages(capsys) -> None:
    """Messages below the configured level must not be emitted."""
    configure_logging("ERROR")

    logger = get_logger("tests.test_logging")
    logger.info("should_not_appear")
    logger.error("should_appear")

    captured = capsys.readouterr()
    output = captured.out.strip()
    assert "should_not_appear" not in output
    assert "should_appear" in output
