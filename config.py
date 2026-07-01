from pydantic_settings import BaseSettings, SettingsConfigDict

# configuracion para la base de datos y sqlalchemy

class Settings(BaseSettings):
    database_url: str

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()