 🤖 Multi-Agent AI Sales Assistant

Sistema de asistente de ventas basado en múltiples agentes de IA usando OpenAI Agents SDK.

---

## 🚀 Características

- 🧠 Agente de productos (consulta DB)
- 🎯 Agente recomendador (filtrado inteligente)
- 🔧 Tools conectadas a PostgreSQL
- 💾 Persistencia de datos
- ⚡ Uso de agentes con system prompts optimizados

---

## 🏗️ Arquitectura

- FastAPI (backend)
- PostgreSQL (base de datos)
- OpenAI Agents SDK (agentes)
- Tools personalizadas (queries reales)

---

## 🧪 Ejemplos

### Input

quiero zapatillas baratas


### Output
- Producto 1
- Producto 2

---

## 🧠 Lo interesante

- Evita alucinaciones usando tools
- Manejo de intención (precio, categoría)
- Normalización de lenguaje natural

---

## API key openai
- Se recomienda tener una API key de OPENAI para poder probar el agente



## ⚙️ Cómo ejecutar

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload