"""Monta as configurações da aplicação"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Configurações globais do sistema, carregadas
    a partir do .env
    """

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    DATABASE_URL: str | None = None
    CLIENT_ID: int | None = None
    CLIENT_SECRET: str | None = None
    SECRET_KEY: str | None = None
    ALGORITHM: str | None = None
    ACCESS_TOKEN_EXPIRE_MINUTES: str | None = None
    ACCESS_TOKEN_EXPIRE_DAYS: str | None = None
    COOKIE_DOMAIN: str | None = None
    COOKIE_SAMESITE: str | None = None
    COOKIE_SECURE: bool | None = None
    COOKIE_ORIGIN: str | None = None


settings = Settings()
