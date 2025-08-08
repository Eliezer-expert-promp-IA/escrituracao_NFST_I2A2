import json
import logging
import os
from logging.handlers import RotatingFileHandler
from pathlib import Path


def configure_logging(log_directory: str | os.PathLike = "logs", level: int = logging.INFO) -> None:
    Path(log_directory).mkdir(parents=True, exist_ok=True)
    log_path = Path(log_directory) / "app.log"

    formatter = logging.Formatter(
        fmt='{"time": "%(asctime)s", "level": "%(levelname)s", "name": "%(name)s", "message": "%(message)s"}',
        datefmt="%Y-%m-%dT%H:%M:%S%z",
    )

    file_handler = RotatingFileHandler(log_path, maxBytes=2_000_000, backupCount=3)
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    root_logger = logging.getLogger()
    root_logger.setLevel(level)

    # Avoid duplicate handlers if reconfigured
    root_logger.handlers = []
    root_logger.addHandler(file_handler)
    root_logger.addHandler(console_handler)


def log_json(logger: logging.Logger, level: int, **payload: dict) -> None:
    logger.log(level, json.dumps(payload, ensure_ascii=False))