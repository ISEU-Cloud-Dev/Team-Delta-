from datetime import datetime, timedelta
from sqlalchemy.orm import Session

from modelos.notificacion import Notificacion
from modelos.tarea import Tarea


class NotificacionService:
    @staticmethod
    def get_model():
        return Notificacion

    @staticmethod
    def generar_recordatorios(db: Session):
        ahora = datetime.utcnow()
        limite = ahora + timedelta(hours=24)

        tareas = (
            db.query(Tarea)
            .filter(Tarea.fecha_vencimiento.isnot(None))
            .filter(Tarea.fecha_vencimiento >= ahora)
            .filter(Tarea.fecha_vencimiento <= limite)
            .all()
        )

        creadas = []
        for tarea in tareas:
            existe = (
                db.query(Notificacion)
                .filter(Notificacion.tarea_id == tarea.id)
                .first()
            )
            if existe:
                continue

            mensaje = (
                f"Recordatorio: la tarea '{tarea.titulo}' vence el {tarea.fecha_vencimiento}."
            )
            notificacion = Notificacion(tarea_id=tarea.id, mensaje=mensaje, estado="pendiente")
            db.add(notificacion)
            db.commit()
            db.refresh(notificacion)
            creadas.append(notificacion)

        return creadas
