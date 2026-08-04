from fastapi import FastAPI

from auth.database import init_db

# Router existente
from controlador.controlador import router

# Nuevos routers
from controlador.tablero_controller import router as tablero_router
from controlador.columna_controller import router as columna_router
from controlador.tarea_controller import router as tarea_router
from controlador.auth_controlador import router as auth_router


# Configuración de la aplicación FastAPI
app = FastAPI(
    title="API de Gestion de Tareas - Team Delta",
    version="1.0.0"
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


init_db()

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