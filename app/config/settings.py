from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )

    app_name: str = "SqlAlchemy FastAPI Example"
    host: str = "127.0.0.1"
    port: int = 8080
    database_url: str = "sqlite:///./test.db"


settings = Settings()


def get_settings():
    return settings
