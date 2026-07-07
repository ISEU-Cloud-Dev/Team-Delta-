from sqlalchemy import String
from sqlalchemy import ForeignKey

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from auth.database import Base


class Columna(Base):
    __tablename__ = "columnas"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    nombre: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    posicion: Mapped[int] = mapped_column(
        nullable=False
    )

    tablero_id: Mapped[int] = mapped_column(
        ForeignKey("tableros.id"),
        nullable=False
    )

    tablero = relationship(
        "Tablero",
        back_populates="columnas"
    )

    tareas = relationship(
        "Tarea",
        back_populates="columna",
        cascade="all, delete-orphan"
    )

    posicion: Mapped[int] = mapped_column(
    nullable=False
    )