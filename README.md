# Multi-Node AI Chatbot — LangGraph Intent Routing

A Python prototype demonstrating conditional LLM workflow orchestration with LangGraph. A user request is classified and routed to a specialized calculation or translation node, using GPT-4o through LangChain.

## Architecture

```mermaid
flowchart TD
    U[User query] --> API[FastAPI POST /chat]
    API --> I[LLM intent classifier]
    I -->|calculate| C[Calculation node]
    I -->|translate| T[Translation node]
    C --> E[End]
    T --> E
    E --> R[API response]
```

## Features

- LLM-based intent classification.
- Conditional routing using LangGraph StateGraph.
- Specialized calculation and translation prompts.
- Shared dictionary state across workflow nodes.
- FastAPI endpoint with Pydantic request and response schemas.

## Technology stack

Python, LangGraph, LangChain, OpenAI GPT-4o, FastAPI, Pydantic and python-dotenv.

## Local setup

```bash
git clone https://github.com/himanshuyadav03/multi-node-chat-bot.git
cd multi-node-chat-bot
python -m venv .venv
```

Activate the virtual environment, then install dependencies:

```bash
pip install -r requirements.txt
pip install fastapi uvicorn pydantic python-dotenv
```

Create a local .env file containing OPENAI_API_KEY with your own API key. Never commit credentials. The current llm.py also imports config.py; retain or resolve that import as appropriate for your local setup.

```bash
uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs for Swagger UI. Dependency versions are not pinned and compatibility with current LangChain releases has not been tested.

## API

POST /chat

Example request:

```json
{"query": "Translate hello into Hindi"}
```

Another example:

```json
{"query": "Calculate 25 multiplied by 12"}
```

The response schema contains a result string. Currently, the API may return a string representation of the graph state rather than only the answer.

## Source files

| File | Responsibility |
| --- | --- |
| main.py | FastAPI endpoint and schemas |
| graphh.py | Graph construction and conditional routing |
| llm.py | GPT-4o model configuration |
| nodes/intentclas.py | Intent classification |
| nodes/calculator.py | LLM-based calculation |
| nodes/translate.py | LLM-based translation |

## Limitations and future improvements

- Only calculate and translate intents are supported; add fallback routing for unexpected classifier output.
- Calculation is LLM-based, not a deterministic arithmetic tool.
- Standardize the node result key and extract the answer explicitly in the API.
- Add structured intent output, dependency version pins and automated tests.
- Add conversation persistence, tool calling and additional specialized workflows in future versions.

This is a graph-based orchestration prototype, not an autonomous multi-agent system.

## Author

Himanshu Yadav
