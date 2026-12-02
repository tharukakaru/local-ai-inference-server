from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal
from time import perf_counter

from backend import OllamaBackend

app = FastAPI(
    title="Local AI Inference Server",
    description="Local language model inference API powered by Ollama",
    version="0.1.0"
)

backend = OllamaBackend()


class GenerateRequest(BaseModel):
    model: str = "qwen2.5:1.5b"
    prompt: str = Field(min_length=1, max_length=20000)
    temperature: float = Field(default=0.2, ge=0, le=2)


class Message(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str = Field(min_length=1, max_length=20000)


class ChatRequest(BaseModel):
    model: str = "qwen2.5:1.5b"
    messages: list[Message] = Field(min_length=1, max_length=50)


def performance(data, start):
    tokens = data.get("eval_count", 0)
    duration = data.get("eval_duration", 0)

    return {
        "latency_ms": round((perf_counter() - start) * 1000, 2),
        "generated_tokens": tokens,
        "tokens_per_second": round(
            tokens / (duration / 1e9), 2
        ) if duration else 0
    }


@app.get("/")
def root():
    return {
        "service": "Local AI Inference Server",
        "version": "0.1.0",
        "docs": "/docs"
    }


@app.get("/health")
def health():
    try:
        backend.models()
        return {"status": "healthy", "ollama": "connected"}
    except Exception:
        raise HTTPException(503, "Ollama unavailable")


@app.get("/v1/models")
def models():
    try:
        return backend.models()
    except Exception:
        raise HTTPException(503, "Model server unavailable")


@app.post("/v1/generate")
def generate(request: GenerateRequest):
    start = perf_counter()

    try:
        data = backend.generate(
            request.model,
            request.prompt,
            request.temperature
        )

        return {
            "model": request.model,
            "response": data["response"],
            "performance": performance(data, start)
        }
    except Exception:
        raise HTTPException(502, "Generation failed")


@app.post("/v1/chat")
def chat(request: ChatRequest):
    start = perf_counter()

    try:
        data = backend.chat(
            request.model,
            [message.model_dump() for message in request.messages]
        )

        return {
            "model": request.model,
            "message": data["message"],
            "performance": performance(data, start)
        }
    except Exception:
        raise HTTPException(502, "Chat inference failed")
