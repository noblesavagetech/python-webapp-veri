"""Logging utility."""

import logging
import os


def get_logger(name: str) -> logging.Logger:
    """Return a configured logger for the given module name."""
    level = os.getenv("LOG_LEVEL", "INFO").upper()
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
    return logging.getLogger(name)
