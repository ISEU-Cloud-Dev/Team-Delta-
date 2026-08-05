from datetime import datetime

from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import DateTime
from sqlalchemy import Boolean
from sqlalchemy import ForeignKey

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from auth.database import Base


class Tarea(Base):
    __tablename__ = "tareas"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    titulo: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    descripcion: Mapped[str] = mapped_column(
        Text,
        nullable=True
    )

    fecha_vencimiento: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=True
    )

    completada: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )

    columna_id: Mapped[int] = mapped_column(
        ForeignKey("columnas.id"),
        nullable=False
    )

    responsable: Mapped[str] = mapped_column(String(100), nullable=True)
    prioridad: Mapped[str] = mapped_column(String(20), nullable=True)

    columna = relationship(
        "Columna",
        back_populates="tareas"
    )
    notificaciones = relationship("Notificacion", back_populates="tarea", cascade="all, delete-orphan")