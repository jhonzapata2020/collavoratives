"""Configuracion centralizada del sistema de logs."""

from __future__ import annotations

import logging
from pathlib import Path


LOG_DIR = Path(__file__).resolve().parent.parent / "logs"
LOG_FILE = LOG_DIR / "software_fj.log"


def configure_logger() -> logging.Logger:
    """Configura y retorna el logger principal del sistema."""
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("software_fj")
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.propagate = False
    return logger


LOGGER = configure_logger()
