from fastapi import APIRouter, Depends, HTTPException, status

from sqlalchemy.orm import Session

from auth.database import get_db

from services.columna_service import ColumnaService

from schemas.columna_schema import (
    ColumnaCreate,
    ColumnaUpdate,
    ColumnaResponse
)

router = APIRouter(
    tags=["Columnas"]
)


@router.post(
    "/tableros/{tablero_id}/columnas",
    response_model=ColumnaResponse,
    status_code=status.HTTP_201_CREATED
)
def crear_columna(
        tablero_id: int,
        columna: ColumnaCreate,
        db: Session = Depends(get_db)
):
    """Crear una columna dentro de un tablero existente."""

    nueva = ColumnaService.crear(
        db,
        tablero_id,
        columna
    )

    if not nueva:
        raise HTTPException(
            status_code=404,
            detail="Tablero no encontrado"
        )

    return nueva


@router.get(
    "/columnas/{columna_id}",
    response_model=ColumnaResponse
)
def obtener_columna(
        columna_id: int,
        db: Session = Depends(get_db)
):
    """Consultar una columna por ID."""

    columna = ColumnaService.obtener(
        db,
        columna_id
    )

    if not columna:
        raise HTTPException(
            status_code=404,
            detail="Columna no encontrada"
        )

    return columna


@router.get(
    "/tableros/{tablero_id}/columnas"
)
def listar_columnas(
        tablero_id: int,
        db: Session = Depends(get_db)
):
    """Listar las columnas asociadas a un tablero."""
    return ColumnaService.listar_por_tablero(
        db,
        tablero_id
    )


@router.put(
    "/columnas/{columna_id}",
    response_model=ColumnaResponse
)
def actualizar_columna(
        columna_id: int,
        datos: ColumnaUpdate,
        db: Session = Depends(get_db)
):
    """Actualizar una columna existente."""

    columna = ColumnaService.actualizar(
        db,
        columna_id,
        datos
    )

    if not columna:
        raise HTTPException(
            status_code=404,
            detail="Columna no encontrada"
        )

    return columna


@router.delete(
    "/columnas/{columna_id}"
)
def eliminar_columna(
        columna_id: int,
        db: Session = Depends(get_db)
):
    """Eliminar una columna existente."""

    eliminado = ColumnaService.eliminar(
        db,
        columna_id
    )

    if not eliminado:
        raise HTTPException(
            status_code=404,
            detail="Columna no encontrada"
        )

    return {
        "mensaje": "Columna eliminada"
    }