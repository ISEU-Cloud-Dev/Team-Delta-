from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from auth.config import settings

engine = create_engine(
    settings.DATABASE_URL or settings.database_url,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def create_tables(engine_to_use=None):
    from modelos import initialize_models

    initialize_models()
    Base.metadata.create_all(bind=engine_to_use or engine)


def init_db():
    try:
        create_tables()
    except Exception:
        # Permite que la app arranque en entornos donde la BD aún no está disponible,
        # como CI o despliegues tempranos.
        pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()