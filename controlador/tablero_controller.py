from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from auth.database import get_db

from services.tablero_service import TableroService

from schemas.tablero_schema import (
    TableroCreate,
    TableroUpdate,
    TableroResponse
)

router = APIRouter(
    prefix="/tableros",
    tags=["Tableros"]
)


@router.post("", response_model=TableroResponse)
def crear_tablero(
        tablero: TableroCreate,
        db: Session = Depends(get_db)
):
    return TableroService.crear(db, tablero)


@router.get("/{tablero_id}",
            response_model=TableroResponse)
def obtener_tablero(
        tablero_id: int,
        db: Session = Depends(get_db)
):

    tablero = TableroService.obtener(
        db,
        tablero_id
    )

    if not tablero:
        raise HTTPException(
            status_code=404,
            detail="Tablero no encontrado"
        )

    return tablero


@router.get("")
def listar_tableros(
        db: Session = Depends(get_db)
):
    return TableroService.listar(db)


@router.put("/{tablero_id}",
            response_model=TableroResponse)
def actualizar_tablero(
        tablero_id: int,
        datos: TableroUpdate,
        db: Session = Depends(get_db)
):

    tablero = TableroService.actualizar(
        db,
        tablero_id,
        datos
    )

    if not tablero:
        raise HTTPException(
            status_code=404,
            detail="Tablero no encontrado"
        )

    return tablero


@router.delete("/{tablero_id}")
def eliminar_tablero(
        tablero_id: int,
        db: Session = Depends(get_db)
):

    eliminado = TableroService.eliminar(
        db,
        tablero_id
    )

    if not eliminado:
        raise HTTPException(
            status_code=404,
            detail="Tablero no encontrado"
        )

    return {"mensaje": "Tablero eliminado"}