from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from auth.database import init_db, SessionLocal
from services.scheduler_service import iniciar_scheduler

# Router existente
from controlador.controlador import router

# Nuevos routers
from controlador.tablero_controller import router as tablero_router
from controlador.columna_controller import router as columna_router
from controlador.tarea_controller import router as tarea_router
from controlador.auth_controlador import router as auth_router
from controlador.notificacion_controller import router as notificacion_router


# Configuración de la aplicación FastAPI
app = FastAPI(
    title="API de Gestion de Tareas - Team Delta",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

init_db()
iniciar_scheduler(SessionLocal)

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/", include_in_schema=False)
def serve_login():
    return FileResponse("Front_end/login.html")

# Router principal existente
app.include_router(router)

# CRUD de Tableros
app.include_router(tablero_router)

# CRUD de Columnas
app.include_router(columna_router)

# CRUD de Tareas
app.include_router(tarea_router)

# Autenticación
app.include_router(auth_router)

# Notificaciones y recordatorios
app.include_router(notificacion_router)

app.mount("/", StaticFiles(directory="Front_end", html=True), name="frontend")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
