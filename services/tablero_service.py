from sqlalchemy.orm import Session

from modelos.tablero import Tablero


class TableroService:

    @staticmethod
    def crear(db: Session, datos):
        tablero = Tablero(**datos.model_dump())

        db.add(tablero)
        db.commit()
        db.refresh(tablero)

        return tablero

    @staticmethod
    def obtener(db: Session, tablero_id: int):

        return db.query(Tablero)\
            .filter(Tablero.id == tablero_id)\
            .first()

    @staticmethod
    def listar(db: Session):

        return db.query(Tablero).all()

    @staticmethod
    def actualizar(db: Session, tablero_id: int, datos):

        tablero = db.query(Tablero)\
            .filter(Tablero.id == tablero_id)\
            .first()

        if not tablero:
            return None

        update_data = datos.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(tablero, key, value)

        db.commit()
        db.refresh(tablero)

        return tablero

    @staticmethod
    def eliminar(db: Session, tablero_id: int):

        tablero = db.query(Tablero)\
            .filter(Tablero.id == tablero_id)\
            .first()

        if not tablero:
            return False

        db.delete(tablero)
        db.commit()

        return True