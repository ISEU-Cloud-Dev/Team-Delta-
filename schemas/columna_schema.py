from pydantic import BaseModel
from typing import Optional


class ColumnaCreate(BaseModel):
    nombre: str
    posicion: int


class ColumnaUpdate(BaseModel):
    nombre: Optional[str] = None
    posicion: Optional[int] = None


class ColumnaResponse(BaseModel):
    id: int
    nombre: str
    posicion: int
    tablero_id: int

    class Config:
        from_attributes = True