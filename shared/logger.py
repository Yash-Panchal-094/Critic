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
    logging.getLogger(__name__).info("Root logger configured with level %s", LOG_LEVEL)
    _configured = True


def get_logger(name: str) -> Logger:
    _configure_root_logger()
    return logging.getLogger(name)

def set_log_level(level_name: str) -> None:
    """
    Updates the root logger level at runtime.
    """
    level = getattr(logging, level_name.upper(), logging.INFO)
    root = logging.getLogger()
    root.setLevel(level)


