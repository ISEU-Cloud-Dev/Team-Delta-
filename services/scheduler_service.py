from apscheduler.schedulers.background import BackgroundScheduler
from services.notificacion_service import NotificacionService

scheduler = BackgroundScheduler(daemon=True)


def iniciar_scheduler(db_factory):
    if scheduler.get_jobs():
        return scheduler

    scheduler.add_job(
        lambda: _ejecutar_recordatorios(db_factory),
        "interval",
        hours=1,
        id="recordatorios",
    )
    scheduler.start()
    return scheduler


def _ejecutar_recordatorios(db_factory):
    db = db_factory()
    try:
        NotificacionService.generar_recordatorios(db)
    finally:
        db.close()
