"""pachinko Settings."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Settings for pachinko."""

    model_config = SettingsConfigDict(
        env_prefix="PACHINKO",
        env_file=".env-pachinko",
    )
    debug: bool = False
