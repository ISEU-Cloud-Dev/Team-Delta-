from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class TareaCreate(BaseModel):
    titulo: str
    descripcion: Optional[str] = None
    fecha_vencimiento: Optional[datetime] = None
    completada: bool = False


class TareaUpdate(BaseModel):
    titulo: Optional[str] = None
    descripcion: Optional[str] = None
    fecha_vencimiento: Optional[datetime] = None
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
