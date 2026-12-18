"""Structured JSON logging configuration for all services.

Configures :mod:`structlog` to emit one JSON object per log line to stdout,
so container logs can be ingested by any log collector (Loki, ELK, etc.).
"""

import logging
import sys
from typing import Any

import structlog


def configure_logging(log_level: str = "INFO") -> None:
    """Configure structlog JSON logging to stdout for the current process.

    Args:
        log_level: Minimum log level as a string (e.g. ``"DEBUG"``, ``"INFO"``,
            ``"WARNING"``, ``"ERROR"``). Defaults to ``"INFO"``.
    """
    level = getattr(logging, log_level.upper(), logging.INFO)

    logging.basicConfig(
        format="%(message)s",
        stream=sys.stdout,
        level=level,
        force=True,
    )

    structlog.configure(
        processors=[
            structlog.contextvars.merge_contextvars,
            structlog.processors.add_log_level,
            structlog.processors.TimeStamper(fmt="iso", utc=True),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.JSONRenderer(),
        ],
        logger_factory=structlog.PrintLoggerFactory(),
        wrapper_class=structlog.make_filtering_bound_logger(level),
        context_class=dict,
        cache_logger_on_first_use=True,
    )


def get_logger(name: str) -> Any:
    """Return a structlog bound logger for the given module name.

    Args:
        name: Usually ``__name__`` of the calling module.

    Returns:
        A configured structlog bound logger emitting JSON to stdout.
    """
    return structlog.get_logger(name)
