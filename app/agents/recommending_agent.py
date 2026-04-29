from agents import Agent, Runner
from dotenv import load_dotenv
from app.tools.tools_agents import buscar_productos,obtener_productos_por_categoria


load_dotenv(override=True)

with open("app/prompts/recomendador.md","r",encoding="utf-8") as file:
    instructions = file.read()


# Crear el agente recomendador utilizando las mismas herramientas que el agente de productos
agent_recommending = Agent(
    name="Agent Recommending",
    instructions=instructions,
    model="gpt-4.1",
    tools=[buscar_productos,obtener_productos_por_categoria]
)

