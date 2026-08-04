from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app import app
from auth.database import Base
from auth.security import hash_password
from controlador import auth_controlador
from modelos.usuario import Usuario


engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
    future=True,
)
TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[auth_controlador.get_db] = override_get_db


def test_login_accepts_json_credentials():
    Base.metadata.create_all(bind=engine)

    with TestingSessionLocal() as db:
        db.add(
            Usuario(
                email="fabiri@example.com",
                username="fabiri",
                hashed_password=hash_password("Fabiomore189"),
            )
        )
        db.commit()

    with TestClient(app) as client:
        response = client.post(
            "/auth/login",
            json={"username": "fabiri", "password": "Fabiomore189"},
        )

    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
