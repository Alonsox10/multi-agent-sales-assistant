from agents import Agent
from dotenv import load_dotenv
from app.tools.tools_agents import buscar_productos,obtener_productos_por_categoria

load_dotenv(override=True)


# Leer las instrucciones desde el archivo productos.md
with open("app/prompts/productos.md", "r", encoding="utf-8") as file:
    instructions = file.read()


agent_products = Agent(
    name="Agent Products",
    instructions=instructions,
    model="gpt-4.1",
    tools=[buscar_productos, obtener_productos_por_categoria]
)