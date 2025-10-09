from pydantic_settings import BaseSettings, SettingsConfigDict


class MainSettings(BaseSettings):
    SECRET_FOR_JWT: str
    CLIENT_PICTURES_PATH: str

    model_config = SettingsConfigDict(env_file=".env", extra="allow")


main_settings = MainSettings()
