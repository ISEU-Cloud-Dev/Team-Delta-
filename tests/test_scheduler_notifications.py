from datetime import datetime, timedelta

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from auth.database import Base
from modelos.columna import Columna
from modelos.notificacion import Notificacion
from modelos.tarea import Tarea
from modelos.tablero import Tablero
from modelos.usuario import Usuario
from services.notificacion_service import NotificacionService


def test_generar_recordatorios_crea_notificacion_para_tarea_proxima():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    Session = sessionmaker(bind=engine)
    db = Session()

    try:
        usuario = Usuario(email="test@example.com", username="tester", hashed_password="x")
        db.add(usuario)
        db.commit()
        db.refresh(usuario)

        tablero = Tablero(nombre="Tablero prueba", descripcion="desc", usuario_id=usuario.id)
        db.add(tablero)
        db.commit()
        db.refresh(tablero)

        columna = Columna(nombre="Por hacer", posicion=1, tablero_id=tablero.id)
        db.add(columna)
        db.commit()
        db.refresh(columna)

        tarea = Tarea(
            titulo="Entregar propuesta",
            descripcion="Enviar antes de la reunión",
            fecha_vencimiento=datetime.utcnow() + timedelta(hours=2),
            responsable="Ana",
            prioridad="Alta",
            columna_id=columna.id,
        )
        db.add(tarea)
        db.commit()
        db.refresh(tarea)

        notificaciones = NotificacionService.generar_recordatorios(db)

        assert len(notificaciones) == 1
        assert notificaciones[0].tarea_id == tarea.id
        assert notificaciones[0].estado in {"enviado", "pendiente"}
    finally:
        db.close()
