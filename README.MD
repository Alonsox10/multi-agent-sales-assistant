 # 🛍️ Sistema Multi-Agente de Ventas con IA

## 🚀 Descripción

Sistema backend construido con FastAPI que utiliza múltiples agentes de IA para recomendar productos de forma inteligente, usando herramientas y memoria persistente.

## 🧠 Arquitectura

* Agente de productos → búsqueda en base de datos
* Agente recomendador → filtra por precio y criterio
* Orquestador → decide qué agente usar

## ⚙️ Tecnologías

* FastAPI
* PostgreSQL
* OpenAI Agents SDK
* Python

## 🧩 Funcionalidades

* Búsqueda por nombre y categoría
* Recomendación por precio (barato, caro, intermedio)
* Memoria conversacional
* Sistema multi-agente con orquestación

## ▶️ Cómo ejecutar

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## 📌 Ejemplo de uso

```json
POST /agent

{
  "message": "quiero zapatillas baratas"
}
```

## 🧠 Aprendizajes

* Arquitectura multi-agente
* Uso de tools en agentes
* Manejo de memoria con base de datos
* Orquestación de agentes

```
```
