from typing import Optional

from pydantic import BaseModel, Field


class TableroCreate(BaseModel):
    nombre: str = Field(..., min_length=1, description="Nombre del tablero")
    descripcion: Optional[str] = Field(default=None, description="Descripción opcional del tablero")
    usuario_id: int = Field(..., gt=0, description="Identificador del usuario propietario")


class TableroUpdate(BaseModel):
    nombre: Optional[str] = Field(default=None, min_length=1, description="Nombre del tablero")
    descripcion: Optional[str] = Field(default=None, description="Descripción opcional del tablero")


class TableroResponse(BaseModel):
    id: int
    nombre: str
    descripcion: Optional[str]
    usuario_id: int

    class Config:
        from_attributes = True