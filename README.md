# AQDI Scientia

**Every Discipline. Every Discovery. One Scientific Intelligence.**

> Created and maintained by **AQDI — Artificial Quantum Dyson Intelligence**.
> Founder: **Abir Maheshwari**.
> AQDI Scientia is an open-source initiative to make specialised scientific intelligence and computational research capabilities accessible to researchers worldwide.

AQDI Scientia (`aqdi-scientia`) is an open-source, model-independent, multi-agent scientific intelligence and execution platform. It combines **100 specialised scientific agents**, **500 modular Agent Skills** across 20 scientific disciplines, deterministic scientific software connectors, literature/database connectors, sandboxed execution, and a strict scientific integrity & provenance engine.

---

## Core Principles

1. **Model-Independent & Local-First**: Works with local models (Ollama, llama.cpp, vLLM, Hugging Face Transformers) and optional hosted APIs (OpenAI, Anthropic, Google Gemini, OpenRouter, or any OpenAI-compatible endpoint). Runs offline with deterministic scientific tools even without an LLM API key.
2. **Executable Scientific Skills**: Skills are not empty prompts. Computational skills execute real numerical, symbolic, statistical, and domain calculations with validated JSON schemas and independent verification checks.
3. **Scientific Integrity & Provenance**: Every output distinguishes established knowledge, peer-reviewed evidence, preprints, reproducible computations, simulations, experimental measurements, theoretical derivations, proposed hypotheses, and unverified AI suggestions.
4. **Sandboxed & Safe**: Untrusted scripts and external research materials run under explicit permissions, timeouts, resource limits, and audit logging.

---

## Architecture

- `core/`: Orchestrator, Agent Runtime, Skill Runtime, Model Router, Tool Registry, Permissions, Provenance, Verification, Audit, Sandbox, and SQLAlchemy Database.
- `agents/`: 100 specialised scientific agent definitions across 10 disciplines + `registry.json`.
- `skills/`: 500 modular skills across 20 categories (25 skills per category) following the Open Agent Skills standard + `registry.json`.
- `providers/`: Modular adapters for Ollama, llama.cpp, vLLM, Hugging Face, OpenAI-compatible, Anthropic, Google Gemini, and OpenRouter.
- `scientific_tools/`: Optional, license-aware connectors for mathematics, physics, chemistry, biology, astronomy, engineering, and data science.
- `interfaces/`: `scientia` CLI (Typer), REST API (FastAPI + OpenAPI), and Web Dashboard (Streamlit).

---

## Installation

```bash
git clone https://github.com/Abiress/aqdi-scientia.git
cd aqdi-scientia
python3.12 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Verify installation:

```bash
scientia doctor
scientia agents list
scientia skills list
```

---

## Model Configuration

Copy `.env.example` to `.env` (never commit `.env`):

```bash
cp .env.example .env
```

### Offline & Local-First Operation

AQDI Scientia defaults to `local_first`. You can run deterministic scientific skills, mathematical verification, and local Ollama / llama.cpp / vLLM models without any paid API keys:

```bash
scientia models detect
scientia models configure --provider ollama --model llama3.2
```

### Optional Online APIs

Set `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, or `OPENROUTER_API_KEY` in your local `.env` file.

---

## CLI Usage

```bash
scientia --help
scientia doctor
scientia agents list
scientia agents info quantum-physicist
scientia skills search "molecular dynamics"
scientia skills install quantum-mechanics
scientia skills validate
scientia models list
scientia tools list
scientia research create --title "Thermal Conductivity Study" --question "Investigate anomalous thermal conductivity in layered crystals"
scientia research run <research_id>
scientia research status <research_id>
scientia research export <research_id> --format markdown
scientia security audit
```

---

## API & Web Dashboard

Start the FastAPI backend:

```bash
uvicorn interfaces.api.app:app --host 127.0.0.1 --port 8000
```

Interactive OpenAPI docs are available at `http://127.0.0.1:8000/docs`.

Start the Streamlit Scientific Dashboard:

```bash
streamlit run interfaces/web/app.py
```

---

## Testing

```bash
pytest
```

---

## Security & Limitations

- See [SECURITY.md](SECURITY.md) for vulnerability reporting and strict secret-handling rules.
- AQDI Scientia aims for verifiable execution and reproducible provenance; it does not guarantee 100% correctness or replace peer review.
- No endorsement by any university, scientific institution, government, or AI provider is implied.

---

## License

Original source code is licensed under the **Apache License 2.0** (see [LICENSE](LICENSE)). Third-party scientific libraries, datasets, and model weights retain their own respective licenses.
