"""Общий журнал действий UI-тестов."""

import logging
import os


def setup_logger():
    """Настраивает отдельный файл журнала для каждого процесса."""
    logger = logging.getLogger("AutomationFramework")
    if not logger.handlers:
        worker = os.getenv("PYTEST_XDIST_WORKER", "local")
        handler = logging.FileHandler(
            f"automation_{worker}.log", encoding="utf-8"
        )
        handler.setFormatter(
            logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
        )
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger
