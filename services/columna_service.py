from sqlalchemy.orm import Session

from modelos.columna import Columna
from modelos.tablero import Tablero


class ColumnaService:

    @staticmethod
    def crear(db: Session, tablero_id: int, datos):

        tablero = db.query(Tablero)\
            .filter(Tablero.id == tablero_id)\
            .first()

        if not tablero:
            return None

        columna = Columna(
            **datos.model_dump(),
            tablero_id=tablero_id
        )

        db.add(columna)
        db.commit()
        db.refresh(columna)

        return columna

    @staticmethod
    def obtener(db: Session, columna_id: int):

        return db.query(Columna)\
            .filter(Columna.id == columna_id)\
            .first()

    @staticmethod
    def listar_por_tablero(db: Session, tablero_id: int):

        return db.query(Columna)\
            .filter(Columna.tablero_id == tablero_id)\
            .all()

    @staticmethod
    def actualizar(db: Session, columna_id: int, datos):

        columna = db.query(Columna)\
            .filter(Columna.id == columna_id)\
            .first()

        if not columna:
            return None

        update_data = datos.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(columna, key, value)

        db.commit()
        db.refresh(columna)

        return columna

    @staticmethod
    def eliminar(db: Session, columna_id: int):

        columna = db.query(Columna)\
            .filter(Columna.id == columna_id)\
            .first()

        if not columna:
            return False

        db.delete(columna)
        db.commit()

        return True