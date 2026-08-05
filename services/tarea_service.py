from sqlalchemy.orm import Session

from modelos.columna import Columna
from modelos.tablero import Tablero
from modelos.tarea import Tarea


class TareaService:

    @staticmethod
    def crear(db: Session, tablero_id: int, columna_id: int, datos):
        tablero = db.query(Tablero).filter(Tablero.id == tablero_id).first()
        if not tablero:
            return None

        columna = db.query(Columna).filter(
            Columna.id == columna_id,
            Columna.tablero_id == tablero_id
        ).first()
        if not columna:
            return None

        tarea = Tarea(**datos.model_dump(), columna_id=columna_id)

        db.add(tarea)
        db.commit()
        db.refresh(tarea)

        return tarea

    @staticmethod
    def obtener(db: Session, tarea_id: int):
        return db.query(Tarea).filter(Tarea.id == tarea_id).first()

    @staticmethod
    def listar_por_columna(db: Session, columna_id: int):
        return db.query(Tarea).filter(Tarea.columna_id == columna_id).all()

    @staticmethod
    def listar_por_tablero(db: Session, tablero_id: int):
        return db.query(Tarea).join(Columna).filter(Columna.tablero_id == tablero_id).all()

    @staticmethod
    def actualizar(db: Session, tarea_id: int, datos):
        tarea = db.query(Tarea).filter(Tarea.id == tarea_id).first()

        if not tarea:
            return None

        update_data = datos.model_dump(exclude_unset=True)

        if "columna_id" in update_data and update_data["columna_id"] is not None:
            nueva_columna_id = update_data["columna_id"]
            columna = db.query(Columna).filter(
                Columna.id == nueva_columna_id,
                Columna.tablero_id == tarea.columna.tablero_id
            ).first()
            if not columna:
                return None

        for key, value in update_data.items():
            setattr(tarea, key, value)

        db.commit()
        db.refresh(tarea)

        return tarea

    @staticmethod
    def eliminar(db: Session, tarea_id: int):
        tarea = db.query(Tarea).filter(Tarea.id == tarea_id).first()

        if not tarea:
            return False

        db.delete(tarea)
        db.commit()

        return True
