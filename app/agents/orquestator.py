from agents import Agent
from dotenv import load_dotenv
from app.agents.agent_products import agent_products
from app.agents.recommending_agent import agent_recommending

load_dotenv(override=True)

# Leer las instrucciones desde el archivo orquestator.md
with open("app/prompts/orquestador.md", "r") as file:
    instructions = file.read()


agent_orquestator = Agent(
    name="Agent orquestator",
    instructions=instructions,
    model="gpt-4.1",
    handoffs=[agent_products, agent_recommending]
)


