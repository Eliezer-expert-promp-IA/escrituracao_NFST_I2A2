import os
from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


@dataclass
class AppConfig:
    gemini_api_key: str | None
    chroma_db_dir: Path
    log_dir: Path


def load_config() -> AppConfig:
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    chroma_db_dir = Path(os.getenv("CHROMA_DB_DIR", "app/data/vectorstore")).resolve()
    log_dir = Path(os.getenv("LOG_DIR", "logs")).resolve()

    chroma_db_dir.mkdir(parents=True, exist_ok=True)
    log_dir.mkdir(parents=True, exist_ok=True)

    return AppConfig(
        gemini_api_key=gemini_api_key,
        chroma_db_dir=chroma_db_dir,
        log_dir=log_dir,
    )