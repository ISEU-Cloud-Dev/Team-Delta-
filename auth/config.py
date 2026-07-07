from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

# configuracion para la base de datos y sqlalchemy

class Settings(BaseSettings):
    DATABASE_URL: str = Field(default="postgresql+psycopg://postgres:root@db:5432/api_db")
    SECRET_KEY: str = Field(default="cambia-esta-clave-por-una-segura")
    ALGORITHM: str = Field(default="HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=30)

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    @property
    def database_url(self) -> str:
        return self.DATABASE_URL


settings = Settings()