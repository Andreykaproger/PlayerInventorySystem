from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__name__).resolve().parent

class Settings(BaseSettings):
    redis_host: str
    redis_port: int
    ch_host: str
    ch_port: int
    ch_username: str
    ch_password: str
    ch_db: str

    model_config = SettingsConfigDict(
        env_file= BASE_DIR / ".env"
    )

settings = Settings()
