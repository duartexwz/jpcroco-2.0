"""Monta as configurações da aplicação"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Configurações globais do sistema, carregadas
    a partir do .env
    """

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    DATABASE_URL: str
    CLIENT_ID: int
    CLIENT_SECRET: str
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRES_MINUTES: str
    ACCESS_TOKEN_EXPIRES_DAY: str
    COOKIE_DOMAIN: str
    COOKIE_SAMESITE: str
    COOKIE_SECURE: bool
    COOKIE_ORIGIN: str


settings = Settings()
