from app.db.connection import get_connection
from loguru import logger



# Función para guardar mensajes en la base de datos
async def save_message(session_id: str, role: str, content: str):
    connection = await get_connection()
    try:
        if role not in ["user","assistant"]:
            raise ValueError("El rol debe ser 'user' o 'assistant'")
        
        query = """
        INSERT INTO conversaciones (session_id, role, content)
        VALUES ($1, $2, $3)
        """

        await connection.execute(query, session_id, role, content)

    except Exception as e:
        logger.error(f"Error al guardar el mensaje: {e}")
        raise ValueError(f"Error al guardar el mensaje en la base de datos: {e}")
    
    finally:
        await connection.close()



async def get_history(session_id: str):
    connection = await get_connection()
    try:
        query = """
        SELECT role, content
        FROM conversaciones
        WHERE session_id = $1
        ORDER BY created_at ASC;
        """

        history = await connection.fetch(query, session_id)
        return [dict(record) for record in history]
    
    except Exception as e:
        logger.error(f"Error al obtener el historial: {str(e)}")
        raise ValueError(f"Error al obtener el historial de la base de datos: {str(e)}")
    finally:
        await connection.close()






