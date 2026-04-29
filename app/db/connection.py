import asyncpg
from dotenv import load_dotenv
import asyncio
import os


load_dotenv(override=True)

async def get_connection():
    try:
        connection = await asyncpg.connect(
            user = os.getenv("DB_USER"),
            password= os.getenv("DB_PASSWORD"),
            database= os.getenv("DB_NAME"),
            host = os.getenv("DB_HOST"),
            port = os.getenv("DB_PORT")   
        )
        print("Conexión a la base de datos exitosa")
        return connection
    except Exception as e:
        raise ValueError(f"Error al conectar a la base de datos: {e}")
