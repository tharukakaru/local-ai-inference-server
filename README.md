# Local AI Inference Server

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Inference-green)
![Ollama](https://img.shields.io/badge/Ollama-Local_LLM-black)
![CI](https://github.com/tharukakaru/local-ai-inference-server/actions/workflows/ci.yml/badge.svg)

A local LLM inference server built with FastAPI and Ollama.

## Features

- Local text generation
- Conversational AI inference
- Model discovery
- Health monitoring
- Request validation
- Response latency and token throughput
- Interactive Swagger documentation
- Six automated API tests
- GitHub Actions CI

## Installation

```bash
pip install -r requirements.txt
ollama pull qwen2.5:1.5b
```

Install and start Ollama separately.

## Run

```bash
python -m uvicorn api:app --host 127.0.0.1 --port 8000
```

API documentation: http://127.0.0.1:8000/docs

## Endpoints

| Method | Endpoint | Function |
|---|---|---|
| GET | /health | Health monitoring |
| GET | /v1/models | Model discovery |
| POST | /v1/generate | Text generation |
| POST | /v1/chat | Conversational inference |

## Testing

```bash
python -m unittest discover -v
```

## Limitations

Experimental local inference server.
Authentication, streaming, rate limiting and production
security are not yet implemented.
Not fully compatible with the OpenAI API.
