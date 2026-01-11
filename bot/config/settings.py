import os
import json
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    BOT_TOKEN: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_HOST: str = "db"
    POSTGRES_PORT: int = 5432

    model_config = SettingsConfigDict(
        env_file=None if os.getenv("IN_DOCKER") == "1" else ".env",
        env_file_encoding="utf-8",
    )

    @property
    def DATABASE_URL(self) -> str:
        return (
            f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )

settings = Settings()


class Config:
    def __init__(self, config_path=os.path.join("bot", "assets", "templates.json")):
        self.config_path = config_path

    def get_value(self, *keys: str):
        with open(self.config_path, "r", encoding="utf-8") as f:
            config_data = json.load(f)
        data = config_data
        for key in keys:
            data = data.get(key, "")
        return data