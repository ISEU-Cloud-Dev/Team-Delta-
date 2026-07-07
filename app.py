from fastapi import FastAPI
from controlador.controlador import router

# Configuración de la aplicación FastAPI y la inclusión del enrutador para manejar las rutas de la API

app = FastAPI(
    title="API de Gestion de Tareas - Team Delta",
    version="1.0.0"
)

app.include_router(router)