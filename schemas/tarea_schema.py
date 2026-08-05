from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class TareaCreate(BaseModel):
    titulo: str = Field(..., min_length=1, description="Título de la tarea")
    descripcion: str = Field(..., min_length=1, description="Descripción detallada de la tarea")
    fecha_vencimiento: datetime = Field(..., description="Fecha de vencimiento de la tarea")
    completada: bool = False
    responsable: Optional[str] = Field(default=None, description="Responsable de la tarea")
    prioridad: Optional[str] = Field(default=None, description="Prioridad de la tarea")


class TareaUpdate(BaseModel):
    titulo: Optional[str] = Field(default=None, min_length=1, description="Título de la tarea")
    descripcion: Optional[str] = Field(default=None, min_length=1, description="Descripción detallada de la tarea")
    fecha_vencimiento: Optional[datetime] = Field(default=None, description="Fecha de vencimiento de la tarea")
    completada: Optional[bool] = None
    responsable: Optional[str] = Field(default=None, description="Responsable de la tarea")
    prioridad: Optional[str] = Field(default=None, description="Prioridad de la tarea")
    columna_id: Optional[int] = Field(default=None, description="Nueva columna de la tarea")


class TareaResponse(BaseModel):
    id: int
    titulo: str
    descripcion: Optional[str]
    fecha_vencimiento: Optional[datetime]
    completada: bool
    columna_id: int
    responsable: Optional[str]
    prioridad: Optional[str]

    class Config:
        from_attributes = True
