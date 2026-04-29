from app.db.connection import get_connection
from agents import function_tool


# Función para obtener productos por nombre
@function_tool
async def buscar_productos(name: str):
    connection = await get_connection()
    try:
        query = """
        SELECT * FROM productos
        WHERE nombre ILIKE $1;
        """

        products = await connection.fetch(query, f"%{name}%")

        return [dict(product) for product in products]

    except Exception as e:
        raise ValueError(f"Error al obtener los productos: {e}")
    
    finally:
        await connection.close()


@function_tool
async def obtener_productos_por_categoria(category: str):
    connection = await get_connection()
    try:
        query = """
        SELECT * FROM productos
        WHERE categoria ILIKE $1;
        """

        producto_category = await connection.fetch(query, f"%{category}%")
        if not producto_category:
            return []
        return [dict(product) for product in producto_category]


    except  Exception as e:
        raise ValueError(f"Error al obtener los productos por categoría: {e}")
    
    finally:
        await connection.close()