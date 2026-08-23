import constants 
from fastapi import FastAPI
from rag.backend.data_models import Prompt, RagResponse
from rag.backend.agents import bot_answer
from rag.backend.middleware import logging_middleware

app = FastAPI()
logging_middleware(app=app)

@app.get("/")
async def status():
    return {"status": "it works"}

# @app.post("/rag/query")
# async def query_documentation(query: Prompt) -> RagResponse:
#     result = await bot_answer(query.prompt)

#     return result

@app.post("/rag/query")
async def query_documentation(query: Prompt) -> RagResponse:
    try:
        result = await bot_answer(query.prompt)
        return result
    except Exception as e:
        raise
