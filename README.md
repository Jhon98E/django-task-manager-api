# 📌 Django Task Manager API

API REST para gestionar tareas con autenticación de usuarios utilizando **Django**, **Django REST Framework** y autenticación basada en **JWT (JSON Web Token)**.

Esta API permite registrar usuarios, iniciar sesión y administrar tareas asociadas a cada usuario de forma segura.

---

# 🚀 Características

- Registro de usuarios
- Autenticación con JWT
- CRUD completo de tareas
- Asociación de tareas a usuarios
- API REST estructurada
- Manejo de autenticación mediante tokens

---

# 🧰 Tecnologías utilizadas

- Python
- Django
- Django REST Framework
- Simple JWT
- SQLite (base de datos por defecto)


---

# ⚙️ Instalación

## 1️⃣ Clonar el repositorio

```bash
git clone https://github.com/Jhon98E/django-task-manager-api.git
````
```bash
cd django-task-manager-api
```

## 2️⃣ Instalar uv (si no lo tienes)
```bash
pip install uv
Ó
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## 3️⃣ Crear entorno virtual e instalar dependencias con pyproject.toml
```bash
uv sync
```

## 4️⃣ Aplicar migraciones
```bash
uv run manage.py makemigrations
```
```bash
uv run manage.py migrate
```

## 5️⃣ Ejecutar servidor
```bash
uv run manage.py runserver
```
## 6️⃣ La API estara ejecutandose en la ruta
```bash
http://127.0.0.1:8000/
```
---
# 🔐 Autenticación
La autenticación se realiza mediante JWT.

## Registro de Usuarios
```bash
POST /api/registrar/
```
### Body
```bash
{
  "username": "test",
  "password": "123456"
}
```

## Login
```bash
POST /api/login/
```
### Body
```bash
{
  "username": "test",
  "password": "123456"
}
```
### Respuesta
```bash
{
  "refresh": "token",
  "access": "token"
}
```

---
# 🔑 Uso del token
El access token debe enviarse en cada petición protegida.

## Header
```bash
Authorization: Bearer ACCESS_TOKEN
```

---
# 📌 Endpoints de la API

## Obtener Todas las Tareas
```bash
GET /api/tareas/
```

## Obtener Tarea por ID
```bash
GET /api/tareas/{id}
```

## Crear Tarea
```bash
POST /api/tareas/
```
### Body
```bash
{
  "titulo": "Aprender Django REST",
  "completado": false
}
```

## Actualizar tarea
```bash
PUT /api/tareas/{id}/
```

## Eliminar tarea
```bash
DELETE /api/tareas/{id}/
```

---
# 🧪 Probando la API

Puedes probar la API utilizando herramientas como:

- Postman

- Insomnia

---
# 📌 Posibles mejoras futuras

- Documentación automática con Swagger

- Sistema de permisos por usuario

- Filtros y búsqueda de tareas

- Paginación de resultados

- Dockerización del proyecto

- Despliegue en la nube