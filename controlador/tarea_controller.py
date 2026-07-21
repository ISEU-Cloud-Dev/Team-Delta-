from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from auth.database import get_db
from schemas.tarea_schema import TareaCreate, TareaResponse, TareaUpdate
from services.tarea_service import TareaService

router = APIRouter(prefix="/tareas", tags=["Tareas"])


@router.post("/tableros/{tablero_id}/columnas/{columna_id}", response_model=TareaResponse)
def crear_tarea(
    tablero_id: int,
    columna_id: int,
    tarea: TareaCreate,
    db: Session = Depends(get_db),
):
    nueva = TareaService.crear(db, tablero_id, columna_id, tarea)

    if not nueva:
        raise HTTPException(status_code=404, detail="Tablero o columna no encontrados")

    return nueva


@router.get("/{tarea_id}", response_model=TareaResponse)
def obtener_tarea(tarea_id: int, db: Session = Depends(get_db)):
    tarea = TareaService.obtener(db, tarea_id)

    if not tarea:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    return tarea


@router.get("/columnas/{columna_id}")
def listar_tareas_por_columna(columna_id: int, db: Session = Depends(get_db)):
    return TareaService.listar_por_columna(db, columna_id)


@router.get("/tableros/{tablero_id}")
def listar_tareas_por_tablero(tablero_id: int, db: Session = Depends(get_db)):
    return TareaService.listar_por_tablero(db, tablero_id)


@router.put("/{tarea_id}", response_model=TareaResponse)
def actualizar_tarea(
    tarea_id: int,
    datos: TareaUpdate,
    db: Session = Depends(get_db),
):
    tarea = TareaService.actualizar(db, tarea_id, datos)

    if not tarea:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    return tarea


@router.delete("/{tarea_id}")
def eliminar_tarea(tarea_id: int, db: Session = Depends(get_db)):
    eliminado = TareaService.eliminar(db, tarea_id)

    if not eliminado:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    return {"mensaje": "Tarea eliminada"}
