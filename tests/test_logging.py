"""Tests for :mod:`bdl_gomel_performance.logging`."""

import json

from bdl_gomel_performance.logging import configure_logging, get_logger


def test_configure_logging_json_output(capsys) -> None:
    """configure_logging must emit JSON to stdout via structlog."""
    configure_logging("INFO")

    logger = get_logger("tests.test_logging")
    logger.info("hello", streamer="test_channel")

    captured = capsys.readouterr()
    log_line = json.loads(captured.out.strip())
    assert log_line["event"] == "hello"
    assert log_line["streamer"] == "test_channel"
    assert log_line["level"] == "info"
    assert "timestamp" in log_line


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
