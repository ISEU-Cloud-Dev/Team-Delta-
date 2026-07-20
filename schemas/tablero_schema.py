from pydantic import BaseModel
from typing import Optional


class TableroCreate(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    usuario_id: int


class TableroUpdate(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None


class TableroResponse(BaseModel):
    id: int
    nombre: str
    descripcion: Optional[str]
    usuario_id: int

    class Config:
        from_attributes = True