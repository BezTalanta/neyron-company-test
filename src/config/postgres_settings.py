from pydantic_settings import BaseSettings, SettingsConfigDict


class PostgresSettings(BaseSettings):
    DRIVER: str
    USERNAME: str
    PASSWORD: str
    HOST: str
    PORT: str
    DB_NAME: str

    model_config = SettingsConfigDict(env_prefix="POSTGRES_", env_file=".env", extra="allow")


postgres_settings = PostgresSettings()
