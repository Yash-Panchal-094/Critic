import logging
from logging import Logger
from .settings import LOG_LEVEL

_configured = False


def _configure_root_logger() -> None:
    global _configured
    if _configured:
        return
    logging.basicConfig(
        level=getattr(logging, LOG_LEVEL, logging.INFO),
        format="%(asctime)s | %(name)s | %(levelname)s | %(message)s",
    )
    _configured = True


def get_logger(name: str) -> Logger:
    _configure_root_logger()
    return logging.getLogger(name)
