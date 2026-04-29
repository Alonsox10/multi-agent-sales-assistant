from fastapi import FastAPI,HTTPException
from pydantic import BaseModel, Field
from typing import Literal
from agents import Runner
from app.agents.agent_products import agent_products
from app.agents.recommending_agent import agent_recommending
from loguru import logger


app = FastAPI()

class Message(BaseModel):
    role: Literal["user","assistant"] = "user"
    message: str = Field(min_length=1)


@app.post("/agent")
async def agent_endpoint(body: Message):
    try:
        logger.info(f"💬 Mensaje recibido: {body.message}")
        response = await Runner.run(agent_recommending, input=body.message)

        logger.info(f"🤖 Respuesta generada: {response.final_output}")
        return {"response": response.final_output}

    except Exception as e:
        logger.error(f"Error al procesar el mensaje: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error al procesar el mensaje: {str(e)}")