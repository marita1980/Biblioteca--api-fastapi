# API Biblioteca – FastAPI + PostgreSQL

Este proyecto es una API REST para la gestión de una biblioteca.

Permite:

- listar libros
- registrar préstamos
- devolver libros
- visualizar un dashboard de préstamos

El proyecto fue desarrollado usando FastAPI y PostgreSQL.

---

# Tecnologías utilizadas

- Python
- FastAPI
- PostgreSQL
- Supabase
- AsyncPG
- Uvicorn

---

# Arquitectura del sistema

Base de datos

PostgreSQL (Supabase)

Tablas principales:

- libros
- usuarios
- prestamos

Vista creada:

dashboard_resumen

La vista permite visualizar:

- total de préstamos
- préstamos activos

---

# Endpoints disponibles

## GET /

Verifica que la API esté funcionando

Ejemplo:

http://127.0.0.1:8000/

---

## GET /libros

Lista todos los libros disponibles en la biblioteca.

Ejemplo:

http://127.0.0.1:8000/libros

---

## POST /prestamos

Permite registrar un préstamo.

Ejemplo de JSON:

{
"id_libro": 1,
"id_usuario": 1,
"fecha_prestamo": "2026-03-06",
"fecha_devolucion": "2026-03-13"
}

---

## PUT /devolver/{id_prestamo}

Permite devolver un libro.

Ejemplo:

http://127.0.0.1:8000/devolver/1

---

## GET /dashboard

Muestra un resumen de préstamos.

Ejemplo de respuesta:

{
"total_prestamos": 2,
"prestamos_activos": 2
}

---

# Instalación del proyecto

1) Clonar repositorio

git clone URL_DEL_REPOSITORIO

2) Crear entorno virtual

python -m venv venv

3) Activar entorno virtual

Windows

venv\Scripts\activate

4) Instalar dependencias

pip install -r requirements.txt

5) Crear archivo .env

DATABASE_URL=postgresql://usuario:password@localhost:5432/postgres

6) Ejecutar servidor

uvicorn main:app --reload

---

# Acceder a la API

Documentación automática:

http://127.0.0.1:8000/docs

---

# Autor

Proyecto desarrollado como práctica profesional para aprendizaje de:

- Backend
- APIs REST
- PostgreSQL
- Seguridad con RLS


METODO