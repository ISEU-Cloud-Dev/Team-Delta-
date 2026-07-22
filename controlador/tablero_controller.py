from fastapi import APIRouter, Depends, HTTPException, status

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


@router.post("", response_model=TableroResponse, status_code=status.HTTP_201_CREATED)
def crear_tablero(
        tablero: TableroCreate,
        db: Session = Depends(get_db)
):
    """Crear un nuevo tablero."""
    return TableroService.crear(db, tablero)


@router.get("/{tablero_id}",
            response_model=TableroResponse)
def obtener_tablero(
        tablero_id: int,
        db: Session = Depends(get_db)
):
    """Consultar un tablero por ID."""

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
    """Listar todos los tableros."""
    return TableroService.listar(db)


@router.put("/{tablero_id}",
            response_model=TableroResponse)
def actualizar_tablero(
        tablero_id: int,
        datos: TableroUpdate,
        db: Session = Depends(get_db)
):
    """Actualizar los datos de un tablero."""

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
    """Eliminar un tablero existente."""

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