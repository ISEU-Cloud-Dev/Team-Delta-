import unittest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app import app
from auth.database import Base, get_db
from modelos.usuario import Usuario


class CrudFlowTests(unittest.TestCase):
    def setUp(self):
        self.engine = create_engine(
            "sqlite://",
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
        )
        self.SessionLocal = sessionmaker(bind=self.engine, autoflush=False, autocommit=False)
        Base.metadata.create_all(bind=self.engine)

        def override_get_db():
            db = self.SessionLocal()
            try:
                yield db
            finally:
                db.close()

        app.dependency_overrides[get_db] = override_get_db
        self.client = TestClient(app)

        db = self.SessionLocal()
        try:
            usuario = Usuario(
                email="admin@example.com",
                username="admin",
                hashed_password="secret",
            )
            db.add(usuario)
            db.commit()
            db.refresh(usuario)
            self.usuario_id = usuario.id
        finally:
            db.close()

    def tearDown(self):
        app.dependency_overrides.clear()
        self.engine.dispose()

    def test_crud_completo_de_tableros_columnas_y_tareas(self):
        # Tableros
        response = self.client.post(
            "/tableros",
            json={"nombre": "Proyecto Demo", "descripcion": "Planificación", "usuario_id": self.usuario_id},
        )
        self.assertEqual(response.status_code, 201)
        tablero = response.json()
        tablero_id = tablero["id"]
        self.assertEqual(tablero["nombre"], "Proyecto Demo")

        response = self.client.get(f"/tableros/{tablero_id}")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["descripcion"], "Planificación")

        response = self.client.put(
            f"/tableros/{tablero_id}",
            json={"nombre": "Proyecto Actualizado"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["nombre"], "Proyecto Actualizado")

        # Columnas
        response = self.client.post(
            f"/tableros/{tablero_id}/columnas",
            json={"nombre": "Pendientes", "posicion": 1},
        )
        self.assertEqual(response.status_code, 201)
        columna = response.json()
        columna_id = columna["id"]

        response = self.client.get(f"/tableros/{tablero_id}/columnas")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 1)

        response = self.client.post(
            f"/tableros/999999/columnas",
            json={"nombre": "No existe", "posicion": 2},
        )
        self.assertEqual(response.status_code, 404)

        # Tareas
        response = self.client.post(
            f"/tareas/tableros/{tablero_id}/columnas/{columna_id}",
            json={
                "titulo": "Implementar login",
                "descripcion": "Crear endpoint",
                "fecha_vencimiento": "2026-07-25T10:00:00",
            },
        )
        self.assertEqual(response.status_code, 201)
        tarea = response.json()
        tarea_id = tarea["id"]
        self.assertEqual(tarea["titulo"], "Implementar login")

        response = self.client.get(f"/tareas/{tarea_id}")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["columna_id"], columna_id)

        response = self.client.put(
            f"/tareas/{tarea_id}",
            json={"titulo": "Implementar login v2", "completada": True},
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["completada"])

        response = self.client.delete(f"/tareas/{tarea_id}")
        self.assertEqual(response.status_code, 200)

        response = self.client.delete(f"/columnas/{columna_id}")
        self.assertEqual(response.status_code, 200)

        response = self.client.delete(f"/tableros/{tablero_id}")
        self.assertEqual(response.status_code, 200)

    def test_validacion_de_campos_obligatorios(self):
        response = self.client.post(
            "/tableros",
            json={"descripcion": "Sin nombre", "usuario_id": self.usuario_id},
        )
        self.assertEqual(response.status_code, 422)

        response = self.client.post(
            "/tareas/tableros/1/columnas/1",
            json={"descripcion": "Falta el título", "fecha_vencimiento": "2026-07-25T10:00:00"},
        )
        self.assertEqual(response.status_code, 422)


if __name__ == "__main__":
    unittest.main()
