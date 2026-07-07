
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

try:
    from app.auth.config import settings
except ModuleNotFoundError:  # pragma: no cover - compatibility for running from the project root
    from auth.config import settings

engine = create_engine(
    settings.DATABASE_URL or settings.database_url,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()