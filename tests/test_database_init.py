from sqlalchemy import create_engine, inspect

from auth.database import create_tables


def test_create_tables_creates_usuario_table():
    engine = create_engine("sqlite:///:memory:", future=True)

    create_tables(engine)

    with engine.connect() as connection:
        inspector = inspect(connection)
        assert inspector.has_table("usuarios")
