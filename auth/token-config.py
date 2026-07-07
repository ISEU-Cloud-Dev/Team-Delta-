import os
from dotenv import load_dotenv
 
load_dotenv()
 
class Settings:
    # Base de datos
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./app.db")
 
    # JWT
    SECRET_KEY: str = os.getenv("SECRET_KEY", "cambia-esta-clave-por-una-segura")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
 
 
settings = Settings()