from sqlalchemy import String
from sqlalchemy import ForeignKey

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from auth.database import Base


class Tablero(Base):
    __tablename__ = "tableros"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    nombre: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    descripcion: Mapped[str] = mapped_column(
        String(255),
        nullable=True
    )

    usuario_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios.id"),
        nullable=False
    )

    usuario = relationship(
        "Usuario",
        back_populates="tableros"
    )

    columnas = relationship(
        "Columna",
        back_populates="tablero",
        cascade="all, delete-orphan"
    )