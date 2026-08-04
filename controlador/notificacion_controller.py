from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from auth.database import get_db
from services.notificacion_service import NotificacionService

router = APIRouter(prefix="/notificaciones", tags=["Notificaciones"])


@router.get("", status_code=status.HTTP_200_OK)
def listar_notificaciones(db: Session = Depends(get_db)):
    return db.query(NotificacionService.get_model()).all()


@router.post("/recordatorios", status_code=status.HTTP_201_CREATED)
def generar_recordatorios(db: Session = Depends(get_db)):
    return NotificacionService.generar_recordatorios(db)
