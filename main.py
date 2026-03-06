from fastapi import FastAPI # Se importa FastAPI para crear la aplicación web y definir los endpoints de la API. 
import asyncpg # Se importa asyncpg para interactuar de manera asíncrona con la base de datos PostgreSQL, lo que permite un mejor rendimiento y escalabilidad en aplicaciones web.
import os # Se importa el módulo os para acceder a las variables de entorno, lo que es útil para mantener la configuración sensible fuera del código fuente.
from dotenv import load_dotenv # Se importa load_dotenv para cargar las variables de entorno desde un archivo .env, lo que permite mantener la configuración sensible fuera del código fuente.
from pydantic import BaseModel # Se importa BaseModel de Pydantic para definir el modelo de datos para el endpoint de préstamos.


load_dotenv() # Carga las variables de entorno desde un archivo .env, lo que permite mantener la configuración sensible fuera del código fuente. Esto es especialmente útil para almacenar información como la URL de la base de datos sin exponerla en el código.

app = FastAPI()
DATABASE_URL = os.getenv("DATABASE_URL")

class Prestamo(BaseModel):
    id_libro: int
    id_usuario: int
    fecha_prestamo: str
    fecha_devolucion: str
    estado: bool = True

@app.get("/")
def inicio():
    return {"message": "API Biblioteca funcionando correctamente"}

@app.get("/dashboard")
async def obtener_dashboard():
    conn = await asyncpg.connect(DATABASE_URL)
    row = await conn.fetchrow("SELECT * FROM dashboard_resumen;")
    await conn.close()
    return dict(row)

@app.get("/libros")  # Se crea un endpoint para listar los libros disponibles
async def listar_libros(): #cuando alguien visite http://127.0.0.1:8000/libros, se ejecutará esta función
    
    conn = await asyncpg.connect(DATABASE_URL) # FastAPI es asíncrono abre una conexión a la base de datos. 
    rows = await conn.fetch("""
        SELECT id_libro, titulo, autor, editorial, stock FROM libros ORDER BY titulo;
    """) # Ejecuta una consulta SQL para obtener los libros disponibles en la base de datos desde postgreSQL. La función fetch() devuelve una lista de filas que cumplen con la consulta.
    await conn.close() #es importante evita consumir demasiadas conexiones.
    return [dict(row) for row in rows] # PostgreSQL devuelve cada fila como un objeto de tipo Record, que es similar a un diccionario. La comprensión de listas convierte cada fila en un diccionario y devuelve una lista de diccionarios como respuesta JSON.


@app.get("/prestamos")  # Endpoint para registrar un nuevo préstamo.
async def listar_prestamos(): # La función recibe un objeto de tipo Prestamo, que es un modelo de datos definido con Pydantic. FastAPI se encargará de validar y convertir automáticamente los datos JSON enviados en la solicitud a una instancia de Prestamo.
    conn = await asyncpg.connect(DATABASE_URL) # Se abre una conexión a la base de datos.
    
    rows = await conn.fetch("""
        SELECT id_prestamo,
               id_libro,
               id_usuario,
               fecha_prestamo,
               fecha_devolucion,
               estado
        FROM prestamos
        ORDER BY id_prestamo;
    """)

    await conn.close()

    return [dict(row) for row in rows]

@app.put("/devolver/{id_prestamo}")  # Endpoint para registrar la devolución de un libro.
async def devolver_libro(id_prestamo: int):
    conn = await asyncpg.connect(DATABASE_URL) # Se abre una conexión a la base de datos.
    

    #1 Obtener libro del préstamo
    prestamo = await conn.fetchrow("""
        SELECT id_libro FROM prestamos  WHERE id_prestamo = $1 """, id_prestamo) # Se abre una conexión a la base de datos para obtener el libro asociado al préstamo que se va a devolver.
    
    if prestamo is None: # Si el stock es None, significa que no se encontró el libro en la base de datos.
        await conn.close()
        return {"error": "Prestamo no existe"}
    
    id_libro = prestamo["id_libro"] # Se obtiene el id del libro del préstamo para poder actualizar el stock posteriormente. 
    
    # 2 actualizar estado préstamo
    await conn.execute("""
        UPDATE prestamos SET estado = false WHERE id_prestamo = $1 """, id_prestamo) # Se ejecuta una consulta SQL para actualizar el estado del préstamo a "devuelto", indicando que el libro ha sido devuelto.
    
    #3 devolver stock del libro
    await conn.execute("""
        UPDATE libros SET stock = stock + 1 WHERE id_libro = $1 """, id_libro) # Se ejecuta una consulta SQL para incrementar el stock del libro en la base de datos, ya que el libro ha sido devuelto.
    
    await conn.close() # Se cierra la conexión a la base de datos.
    return {"message": "libro devuelto correctamente"} # Se devuelve un mensaje de éxito como respuesta JSON.