# main.py
from fastapi import FastAPI, Query
from pydantic import BaseModel
from graphh import graph   # compiled LangGraph workflow
from llm import llm        # your LLM instance


app = FastAPI(title="Chatbot API")



# Request and response schemas
class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    result: str  # store only the chatbot text for cleaner response

# Shared function to process a query
def process_query(query: str) -> str:
    response = graph.invoke({"query": query})
    # If the graph returns a dict with 'messages' or similar, extract text
    if isinstance(response, dict) and "messages" in response:
        return response["messages"][-1]  # last message from bot
    return str(response)

# POST endpoint (API-friendly)
@app.post("/chat", response_model=QueryResponse)
async def chat_post(request: QueryRequest):
    result = process_query(request.query)
    return {"result": result}
