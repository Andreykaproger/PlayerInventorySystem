import logging
from pathlib import Path

from logging.handlers import RotatingFileHandler


LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

def create_logger(name: str, filename: str):
    logger = logging.getLogger(name)

    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    file_handler = RotatingFileHandler(
        LOG_DIR / filename,
        encoding="utf-8",
        maxBytes=10**6,
        backupCount=2
    )

    console_handler = logging.StreamHandler()

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    logger.propagate = False

    return logger

ch_logger = create_logger("clickhouse_work", "ch_log.log")
api_logger = create_logger("inventory_api","api_log.log")
redis_logger = create_logger("redis_connect", "redis_log.log")