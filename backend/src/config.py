"""Application configuration settings."""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""

    app_name: str = "CHANGEME: My API"
    debug: bool = False
    database_url: str  # Required, no default - will fail if not in .env

    class Config:
        env_file = ".env"


settings = Settings()
