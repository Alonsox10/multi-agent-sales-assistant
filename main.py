from fastapi import FastAPI,HTTPException
from pydantic import BaseModel, Field
from typing import Literal
from agents import Runner
from app.agents.orquestator import agent_orquestator
from loguru import logger
from app.db.memory import save_message, get_history
import uuid


app = FastAPI()

class Message(BaseModel):
    message: str = Field(...,min_length=1)

# Generar un session_id único para cada sesión
SESSION_ID = str(uuid.uuid4())

@app.post("/agent")
async def agent_endpoint(body: Message):
    try:

        logger.info(f"💬 Mensaje recibido: {body.message}")

        # Guardar el mensaje del usuario en la base de datos
        await save_message(SESSION_ID, "user", body.message)

        # Obtener el historial de la conversación
        history = await get_history(SESSION_ID)

        # Preparar el historial para enviarlo al agente orquestador
        input_text = history

        response = await Runner.run(agent_orquestator, input=input_text)

        # Guardar la respuesta del agente en la base de datos
        await save_message(SESSION_ID, "assistant", response.final_output)

        logger.info(f"🤖 Respuesta generada: {response.final_output}")
        return {"response": response.final_output}

    except Exception as e:
        logger.error(f"Error al procesar el mensaje: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error al procesar el mensaje: {str(e)}")