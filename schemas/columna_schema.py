from typing import Optional

from pydantic import BaseModel, Field


class ColumnaCreate(BaseModel):
    nombre: str = Field(..., min_length=1, description="Nombre de la columna")
    posicion: int = Field(..., ge=0, description="Posición de la columna dentro del tablero")


class ColumnaUpdate(BaseModel):
    nombre: Optional[str] = Field(default=None, min_length=1, description="Nombre de la columna")
    posicion: Optional[int] = Field(default=None, ge=0, description="Posición de la columna dentro del tablero")


class ColumnaResponse(BaseModel):
    id: int
    nombre: str
    posicion: int
    tablero_id: int

    class Config:
        from_attributes = True