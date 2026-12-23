# AQDI Scientia

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Scientific Agents: 100](https://img.shields.io/badge/Scientific_Agents-100-0F766E.svg)](agents/registry.json)
[![Agent Skills: 500](https://img.shields.io/badge/Agent_Skills-500-7C3AED.svg)](skills/registry.json)
[![Architecture: Local-First](https://img.shields.io/badge/Architecture-Local--First_%26_Model--Independent-1E293B.svg)](#supported-ai-model-providers)
[![Standard: Open Agent Skills](https://img.shields.io/badge/Standard-Open_Agent_Skills-0284C7.svg)](https://agentskills.me/specification)

**Every Discipline. Every Discovery. One Scientific Intelligence.**

> Created and maintained by **AQDI — Artificial Quantum Dyson Intelligence**.
> Founder: **Abir Maheshwari**.
> AQDI Scientia is an open-source initiative to make specialised scientific intelligence and computational research capabilities accessible to researchers worldwide.

AQDI Scientia (`aqdi-scientia`) is an open-source, model-independent, multi-agent scientific intelligence and execution platform. It combines **100 specialised scientific agents**, **500 executable Agent Skills** across 20 scientific disciplines, deterministic scientific software connectors, literature/database connectors, sandboxed execution, and a 9-tier Scientific Integrity & Provenance Engine.

---

## Core Principles

1. **Model-Independent & Local-First**: Works with local models (Ollama, llama.cpp, vLLM, Hugging Face) and optional hosted APIs across **Indian**, **Chinese**, and **Global** AI ecosystems. Runs offline with deterministic scientific tools even without any LLM API key.
2. **Executable Scientific Skills**: Skills are not empty prompts. All 500 skills include `SKILL.md`, JSON input/output schemas, deterministic `scripts/execute.py` kernels, `scripts/validate.py` checks, and unit tests.
3. **Scientific Integrity & Provenance**: Every output distinguishes established knowledge, peer-reviewed evidence, preprints, reproducible computations, simulations, experimental measurements, theoretical derivations, proposed hypotheses, and unverified AI suggestions (Categories A–I).
4. **Sandboxed & Safe**: Scripts execute in an isolated subprocess with CPU/memory/timeout limits, explicit permissions, human-approval gates for sensitive actions, and automated secret scanning.

---

## Supported AI Model Providers

| Region / Group | Providers | Environment Variables |
| --- | --- | --- |
| **Local (Default)** | `ollama`, `llama_cpp`, `vllm`, `huggingface` | `OLLAMA_BASE_URL`, `LLAMA_CPP_BASE_URL`, `VLLM_BASE_URL` |
| **Indian AI** | `sarvam` (Sarvam AI), `krutrim` (Ola Krutrim) | `SARVAM_API_KEY`, `KRUTRIM_API_KEY` |
| **Chinese AI** | `deepseek` (DeepSeek), `qwen` (Alibaba DashScope), `zhipu` (Zhipu GLM), `moonshot` (Moonshot Kimi), `yi` (01.AI Yi) | `DEEPSEEK_API_KEY`, `QWEN_API_KEY`, `ZHIPU_API_KEY`, `MOONSHOT_API_KEY`, `YI_API_KEY` |
| **Global / Western** | `anthropic` (Claude), `openai`, `google` (Gemini), `mistral`, `groq`, `openrouter` | `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY`, `MISTRAL_API_KEY`, `GROQ_API_KEY`, `OPENROUTER_API_KEY` |

---

## How to Use

### 1. Installation

```bash
git clone https://github.com/Abiress/aqdi-scientia.git
cd aqdi-scientia
python3.12 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Verify your environment, agents, skills, tools, and providers:

```bash
scientia doctor
```

### 2. Model Configuration (Local, Indian, Chinese, or Global)

Copy `.env.example` to `.env` (never commit `.env`):

```bash
cp .env.example .env
```

#### Option A: Offline / Local-First (No API Key Required)

```bash
# Detect running local servers (Ollama, llama.cpp, vLLM)
scientia models detect

# Configure Ollama as active model
scientia models configure --provider ollama --model llama3.2 --license-name "Llama-3.2"

# Force strict offline deterministic mode
export SCIENTIA_OFFLINE_MODE=true
```

#### Option B: Indian AI Models (Sarvam AI, Ola Krutrim)

```bash
export SARVAM_API_KEY="your-sarvam-key"
scientia models configure --provider sarvam --model sarvam-m

# Or Ola Krutrim
export KRUTRIM_API_KEY="your-krutrim-key"
scientia models configure --provider krutrim --model Krutrim-spectre-v2
```

#### Option C: Chinese AI Models (DeepSeek, Qwen, Zhipu GLM, Moonshot Kimi, 01.AI Yi)

```bash
export DEEPSEEK_API_KEY="your-deepseek-key"
scientia models configure --provider deepseek --model deepseek-reasoner

# Or Alibaba Qwen
export QWEN_API_KEY="your-qwen-key"
scientia models configure --provider qwen --model qwen-max
```

#### Option D: Claude, Gemini, OpenAI & Global APIs

```bash
# Anthropic Claude
export ANTHROPIC_API_KEY="your-anthropic-key"
scientia models configure --provider anthropic --model claude-sonnet-4-20250514

# Google Gemini
export GEMINI_API_KEY="your-gemini-key"
scientia models configure --provider google --model gemini-2.5-flash
```

---

### 3. CLI Usage (`scientia`)

```bash
# Explore the 100 agents and 500 skills
scientia agents list --discipline physics
scientia agents info astrobiologist
scientia skills search "quantum"
scientia skills install quantum-mechanics
scientia skills validate

# Inspect installed scientific software & licenses
scientia tools list

# Create, run, inspect, and export a multi-agent research workspace
scientia research create --title "Thermal Conductivity Study" --question "Investigate whether a proposed material could have unusual thermal conductivity."
scientia research run <research_id>
scientia research status <research_id>
scientia research export <research_id> --format markdown --out report.md

# Run deterministic benchmarks & repository security audit
scientia benchmark run
scientia security audit
```

---

### 4. REST API Usage (FastAPI)

Start the API server:

```bash
uvicorn interfaces.api.app:app --host 127.0.0.1 --port 8000
```

Interactive OpenAPI documentation is available at `http://127.0.0.1:8000/docs`.

Example API calls:

```bash
# List providers filtered by group (local | indian | chinese | global)
curl http://127.0.0.1:8000/api/v1/models/providers?group=indian
curl http://127.0.0.1:8000/api/v1/models/providers?group=chinese

# Configure a model provider
curl -X POST http://127.0.0.1:8000/api/v1/models/configure \
  -H "Content-Type: application/json" \
  -d '{"provider": "anthropic", "model_name": "claude-sonnet-4-20250514"}'

# Create and execute a research project
curl -X POST http://127.0.0.1:8000/api/v1/research \
  -H "Content-Type: application/json" \
  -d '{"title": "Orbital Study", "question": "Compute orbital mechanics period"}'

# Verify a symbolic identity
curl -X POST http://127.0.0.1:8000/api/v1/verification \
  -H "Content-Type: application/json" \
  -d '{"mode": "symbolic", "lhs": "(x + 1)**2", "rhs": "x**2 + 2*x + 1"}'
```

*(When `SCIENTIA_API_KEY` is set in deployed environments, pass `-H "X-API-Key: <your-key>"` on mutating endpoints.)*

---

### 5. Web Dashboard (Streamlit)

```bash
streamlit run interfaces/web/app.py
```

---

## Repository Structure

- `core/`: Orchestrator, Agent Runtime, Skill Runtime, Model Router, Tool Registry, Permissions, Provenance, Verification, Audit, Sandbox, and SQLAlchemy Database.
- `agents/`: 100 specialised scientific agent profiles across 10 disciplines + `registry.json`.
- `skills/`: 500 modular Agent Skills across 20 categories (25 skills per category) + `registry.json`.
- `providers/`: Modular adapters for local, Indian, Chinese, and global AI model providers.
- `scientific_tools/`: Deterministic computation kernels, tool detectors, and literature connectors (OpenAlex, Crossref, Europe PMC).
- `interfaces/`: `scientia` CLI (Typer), REST API (FastAPI + OpenAPI), and Web Dashboard (Streamlit).

---

## Testing & Security

```bash
pytest tests/ -v
ruff check core providers scientific_tools interfaces tests
scientia security audit
```

- See [SECURITY.md](SECURITY.md) for strict secret-handling rules and vulnerability reporting.
- AQDI Scientia aims for verifiable execution and reproducible provenance; it does not guarantee 100% correctness or replace peer review.
- No endorsement by any university, scientific institution, government, or AI provider is implied.

---

## License

Original source code is licensed under the **Apache License 2.0** (see [LICENSE](LICENSE)). Third-party scientific libraries, datasets, and model weights retain their own respective licenses.
