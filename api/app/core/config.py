# I centralize config so the same code works in local, staging, and prod.
# Only environment variables change between environments.

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "wg-bms-api"
    app_env: str = "local"
    database_url: str

    # I allow loading from a .env file for local dev only.
    model_config = SettingsConfigDict(env_file=".env.local", extra="ignore")


settings = Settings()
