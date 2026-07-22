from sqlalchemy import create_engine

from auth.database import create_tables


def test_create_tables_creates_usuario_table():
    engine = create_engine("sqlite:///:memory:", future=True)

    create_tables(engine)

    assert engine.has_table("usuarios")
