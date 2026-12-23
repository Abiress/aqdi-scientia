# Installation Guide

## Prerequisites
- Python **3.12+**
- Git
- Optional: Ollama, llama.cpp, or vLLM for local LLM inference (not required for deterministic scientific skills)

## Local Setup

```bash
git clone https://github.com/Abiress/aqdi-scientia.git
cd aqdi-scientia
python3.12 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
scientia doctor
```

## Optional PostgreSQL Backend
Install the `postgres` extra and set `SCIENTIA_DATABASE_URL` in `.env`:

```bash
pip install -e ".[dev,postgres]"
export SCIENTIA_DATABASE_URL="postgresql+psycopg://user:password@localhost:5432/scientia"
```
