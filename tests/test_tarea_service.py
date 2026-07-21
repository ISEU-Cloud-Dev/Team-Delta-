import unittest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from auth.database import Base
from modelos.columna import Columna
from modelos.tablero import Tablero
from modelos.usuario import Usuario
from schemas.tarea_schema import TareaCreate, TareaUpdate
from services.tarea_service import TareaService


class TareaServiceTests(unittest.TestCase):
    def setUp(self):
        self.engine = create_engine("sqlite:///:memory:")
        Base.metadata.create_all(bind=self.engine)
        self.Session = sessionmaker(bind=self.engine)

    def test_crud_de_tarea(self):
        db = self.Session()
        try:
            tablero = Tablero(nombre="Proyecto", descripcion="Tablero de prueba", usuario_id=1)
            db.add(tablero)
            db.commit()
            db.refresh(tablero)

            columna = Columna(nombre="Por hacer", posicion=1, tablero_id=tablero.id)
            db.add(columna)
            db.commit()
            db.refresh(columna)

            creada = TareaService.crear(
                db,
                tablero.id,
                columna.id,
                TareaCreate(titulo="Implementar login", descripcion="Crear endpoint", fecha_vencimiento="2026-07-25T10:00:00")
            )

            self.assertEqual(creada.titulo, "Implementar login")
            self.assertEqual(creada.columna_id, columna.id)

            tareas = TareaService.listar_por_columna(db, columna.id)
            self.assertEqual(len(tareas), 1)

            actualizada = TareaService.actualizar(
                db,
                creada.id,
                TareaUpdate(titulo="Implementar login v2", completada=True)
            )

            self.assertEqual(actualizada.titulo, "Implementar login v2")
            self.assertTrue(actualizada.completada)

            eliminado = TareaService.eliminar(db, creada.id)
            self.assertTrue(eliminado)
        finally:
            db.close()


if __name__ == "__main__":
    unittest.main()
