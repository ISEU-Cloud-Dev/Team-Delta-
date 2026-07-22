from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class TareaCreate(BaseModel):
    titulo: str = Field(..., min_length=1, description="Título de la tarea")
    descripcion: str = Field(..., min_length=1, description="Descripción detallada de la tarea")
    fecha_vencimiento: datetime = Field(..., description="Fecha de vencimiento de la tarea")
    completada: bool = False


class TareaUpdate(BaseModel):
    titulo: Optional[str] = Field(default=None, min_length=1, description="Título de la tarea")
    descripcion: Optional[str] = Field(default=None, min_length=1, description="Descripción detallada de la tarea")
    fecha_vencimiento: Optional[datetime] = Field(default=None, description="Fecha de vencimiento de la tarea")
    completada: Optional[bool] = None


class TareaResponse(BaseModel):
    id: int
    titulo: str
    descripcion: Optional[str]
    fecha_vencimiento: Optional[datetime]
    completada: bool
    columna_id: int

    class Config:
        from_attributes = True
