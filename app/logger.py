import logging

from pathlib import Path
from logging.handlers import RotatingFileHandler

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)

api_logger = logging.getLogger("inventory_api")
api_logger.setLevel(logging.INFO)
api_file_handler = RotatingFileHandler(
    LOG_DIR / "api_log.log",
    encoding="utf-8",
    maxBytes=10**6,
    backupCount=2
)
api_file_handler.setFormatter(formatter)
api_logger.addHandler(api_file_handler)
api_console_handler = logging.StreamHandler()
api_console_handler.setFormatter(formatter)
api_logger.addHandler(api_console_handler)


redis_logger = logging.getLogger("redis_connect")
redis_logger.setLevel(logging.INFO)
redis_file_handler = RotatingFileHandler(
    LOG_DIR / "redis_log.log",
    encoding="utf-8",
    maxBytes=10**6,
    backupCount=2
)
redis_file_handler.setFormatter(formatter)
redis_logger.addHandler(redis_file_handler)
redis_console_handler = logging.StreamHandler()
redis_console_handler.setFormatter(formatter)
redis_logger.addHandler(redis_console_handler)


