# API de Gestion de Tareas

## Ejecución local

Para iniciar el backend localmente, ejecuta:

```bash
py -m uvicorn app:app --host 127.0.0.1 --port 8000 --reload
```

Luego abre `http://127.0.0.1:8000/` en el navegador. El backend sirve el frontend estático desde `Front_end/` y evita el uso de `file://`.
