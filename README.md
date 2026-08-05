# 📋 Team Delta - API de Gestión de Tareas

## 📖 Finalidad del Proyecto

Team Delta es una API REST desarrollada para facilitar la gestión de proyectos mediante tableros tipo Kanban. El sistema permite organizar tareas en columnas, asignarlas a usuarios y administrar su ciclo de vida de manera sencilla.

Además, incorpora un sistema de recordatorios automáticos que ayuda a los equipos a no olvidar tareas próximas a vencer, mejorando la organización y productividad.

Su objetivo principal es ofrecer una alternativa ligera y gratuita para la administración de proyectos, inspirada en herramientas como Trello o Jira, pero enfocada en proyectos académicos y pequeños equipos de trabajo.

---

# 🚀 Tecnologías Utilizadas

## Backend
Recordando que en cada uno de los archivos contiene sus respectivas dependencias para su buen funcionamiento.

- Python 3.11+
- FastAPI
- SQLAlchemy
- PostgreSQL
- APScheduler
- Pydantic
- Alembic
- Uvicorn

## Frontend

- HTML5
- CSS3
- JavaScript
- Bootstrap

## DevOps

- Docker
- Docker Compose
- Git
- GitHub

---

# ✨ Características

- ✔ Gestión de usuarios
- ✔ Creación de tableros
- ✔ Administración de columnas
- ✔ Gestión de tareas
- ✔ API REST
- ✔ Base de datos PostgreSQL
- ✔ Recordatorios automáticos mediante Scheduler
- ✔ Arquitectura organizada por capas
- ✔ Documentación automática con Swagger UI
- ✔ Integración Backend + Frontend

---

# 📂 Estructura del Proyecto

```
Team-Delta/
│
├── Back_end/
│   ├── controllers/
│   ├── models/
│   ├── schemas/
│   ├── database/
│   ├── scheduler/
│   ├── app.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── docker-compose.yml
│
├── Front_end/
│   ├── css/
│   ├── js/
│   ├── images/
│   ├── index.html
│   ├── login.html
│   ├── dashboard.html
│   └── ...
│
├── README.md
└── LICENSE
```

---

# ⚙ Instalación

## 1. Clonar el repositorio

```bash
git clone https://github.com/ISEU-Cloud-Dev/Team-Delta-.git
```

Entrar al proyecto

```bash
cd Team-Delta-
```

---

## 2. Crear el entorno virtual

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## 4. Ejecutar la API

```bash
python -m uvicorn app:app --reload
```

La API estará disponible en:

```
http://127.0.0.1:8000
```

---

# 📚 Documentación de la API

FastAPI genera automáticamente la documentación.

Swagger

```
http://127.0.0.1:8000/docs
```

Redoc

```
http://127.0.0.1:8000/redoc
```

---

# 📌 Ejemplos de Uso

## Obtener todas las tareas

### Request

```http
GET /tareas
```

### Respuesta

```json
[
  {
    "id": 1,
    "titulo": "Diseñar Base de Datos",
    "estado": "Pendiente"
  },
  {
    "id": 2,
    "titulo": "Crear API",
    "estado": "En proceso"
  }
]
```

---

## Crear una tarea

### Request

```http
POST /tareas
```

```json
{
    "titulo":"Diseñar interfaz",
    "descripcion":"Pantalla principal",
    "estado":"Pendiente"
}
```

### Respuesta

```json
{
    "mensaje":"Tarea creada correctamente"
}
```

---

## Actualizar una tarea

```http
PUT /tareas/1
```

```json
{
    "estado":"Completada"
}
```

---

## Eliminar una tarea

```http
DELETE /tareas/1
```

---

# 🛠 Arquitectura

El proyecto sigue una arquitectura organizada en capas:

```
Cliente
     │
     ▼
 Frontend
     │
     ▼
 FastAPI
     │
     ▼
 Controladores
     │
     ▼
 Modelos
     │
     ▼
 PostgreSQL
```

---

# 📈 Futuras Mejoras

- Autenticación con JWT.
- Recuperación de contraseña.
- Notificaciones por correo electrónico.
- Integración con Google Calendar.
- Sistema de comentarios.
- Adjuntar archivos a las tareas.
- Roles de usuario (Administrador, Colaborador, Invitado).

---

# 👨‍💻 Desarrolladores

Proyecto desarrollado por el equipo **Team Delta**.

Integrantes:

- Elmer Urbina Merlos
- Jesus Enrique Mora Guradarrama
- Fabio Raúl Flores Moreno

Repositorio Backend:

https://github.com/ISEU-Cloud-Dev/Team-Delta-

Repositorio Frontend:

https://github.com/ISEU-Cloud-Dev/Team-Delta-/tree/main/Front_end

---

# 📄 Licencia

Este proyecto fue desarrollado con fines académicos para la materia de Desarrollo en la Nube.

Se permite su uso como referencia educativa.
