<div align="center">

# AQDI Scientia

**Every Discipline. Every Discovery. One Scientific Intelligence.**

[![Tests](https://github.com/Abiress/aqdi-scientia/actions/workflows/tests.yml/badge.svg)](https://github.com/Abiress/aqdi-scientia/actions/workflows/tests.yml)
[![Lint](https://github.com/Abiress/aqdi-scientia/actions/workflows/lint.yml/badge.svg)](https://github.com/Abiress/aqdi-scientia/actions/workflows/lint.yml)
[![Security Audit](https://github.com/Abiress/aqdi-scientia/actions/workflows/security.yml/badge.svg)](https://github.com/Abiress/aqdi-scientia/actions/workflows/security.yml)
[![Skill & Agent Validation](https://github.com/Abiress/aqdi-scientia/actions/workflows/skill-validation.yml/badge.svg)](https://github.com/Abiress/aqdi-scientia/actions/workflows/skill-validation.yml)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Version: 0.2.0](https://img.shields.io/badge/Version-0.2.0-059669.svg)](CHANGELOG.md)
[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![GitHub stars](https://img.shields.io/github/stars/Abiress/aqdi-scientia?style=flat)](https://github.com/Abiress/aqdi-scientia/stargazers)
[![Scientific Agents: 100](https://img.shields.io/badge/Scientific_Agents-100-0F766E.svg)](agents/registry.json)
[![Agent Skills: 500](https://img.shields.io/badge/Agent_Skills-500-7C3AED.svg)](skills/registry.json)
[![Architecture: Local-First](https://img.shields.io/badge/Architecture-Local--First_%26_Model--Independent-1E293B.svg)](#supported-ai-model-providers)
[![Standard: Open Agent Skills](https://img.shields.io/badge/Standard-Open_Agent_Skills-0284C7.svg)](https://agentskills.me/specification)

</div>

> Created and maintained by **AQDI — Artificial Quantum Dyson Intelligence**.
> Founder: **Abir Maheshwari**.
> AQDI Scientia is an open-source initiative to make specialised scientific intelligence, AI co-scientist workflows, and reproducible computational research accessible to researchers worldwide.

AQDI Scientia (`aqdi-scientia`) is an open-source, model-independent, multi-agent scientific intelligence and execution platform. Rather than a collection of static prompts, it provides **100 specialised scientific agents**, **500 executable Agent Skills** across **20 scientific disciplines**, sandboxed deterministic computation, literature/DOI connectors, and a 9-tier Scientific Integrity & Provenance Engine.

---

## Latest Upgrades (v0.2.0)

- **One-Command Discovery (`scientia solve`)**: Run a single command (`scientia solve "..." --all-fields` or `POST /api/v1/solve`) to automatically infer required fields, engage specialists across all 20 disciplines, execute skills, and generate a provenance-tracked report.
- **20-Discipline Auto-Inference**: Understands natural-language projects (e.g. batteries, CRISPR, exoplanets, supply chains) and routes them to the right specialists and skills.
- **Novelty & Epistemic Honesty Engine**: Checks findings against prior art (`POST /api/v1/discovery/novelty`) and classifies them as `SIMILAR_TO_EXISTING`, `POTENTIALLY_NOVEL`, or `UNKNOWN_INSUFFICIENT_EVIDENCE` ("I don't know").
- **Permission-Gated File Uploads**: Upload CSV, JSON, FASTA, or numeric datasets (`human_approved=true`) with immutable raw storage and SHA-256 checksums.
- **Global, Indian & Chinese AI Support**: Works local-first (`ollama`, `llama_cpp`, `vllm`) or with Indian (`sarvam`, `krutrim`), Chinese (`deepseek`, `qwen`, `zhipu`, `moonshot`, `yi`), and Global (`anthropic` Claude, `openai`, `google` Gemini, `mistral`, `groq`, `openrouter`) providers.
- **Analytical & Commercial Verification**: Tested across all 20 skill categories with analytical reference benchmarks and Apache-2.0 license compliance.

---

## What Can AQDI Scientia Be Used For?

- **AI Co-Scientist & Multi-Agent Research**: Automatically decompose cross-disciplinary questions (e.g. condensed matter physics + materials chemistry + thermodynamics) and coordinate specialist agents via structured messages.
- **Executable Scientific Computing**: Run real deterministic calculations using SymPy, NumPy, SciPy, and domain kernels across Physics, Mathematics, Chemistry, Biology, Medicine, Astronomy, Earth Sciences, Engineering, Quantum Computing, Materials Science, Environment, Agriculture, Archaeology, Economics, and Neuroscience.
- **Dataset-Backed Reproducible Research**: Upload CSV, JSON, FASTA, or numeric datasets with explicit human-in-the-loop permission (`human_approved=true`), preserve raw files untouched with SHA-256 checksums, and export Markdown/JSON reproducibility reports.
- **Scientific Claim & Citation Verification**: Separate established knowledge, peer-reviewed evidence, preprints, reproducible computations, simulations, experimental measurements, theoretical derivations, hypotheses, and unverified AI suggestions (Evidence Categories A–I).
- **Offline & Air-Gapped Research**: Operate completely offline with local LLMs (Ollama, llama.cpp, vLLM) and deterministic scientific libraries without paid cloud API keys.
- **Extensible Agent Skills Marketplace**: Install, remove, validate, and contribute modular skills following the Open Agent Skills standard (`SKILL.md` + JSON schemas + `execute.py` + `validate.py` + `tests/`).

---

## How It Works

<div align="center">
  <img src="docs/images/scientia-dashboard.png" alt="AQDI Scientia Command Centre Dashboard" width="90%" />
</div>

### Live Working Screenshots

| Command Centre & Research | 100 Scientific Agents Directory |
| --- | --- |
| ![Command Centre](docs/images/scientia-dashboard.png) | ![Scientific Agent Directory](docs/images/scientia-agents.png) |

| 500 Executable Skills Marketplace | Permission-Gated Research & File Upload |
| --- | --- |
| ![Scientific Skill Marketplace](docs/images/scientia-skills.png) | ![Research Workspace](docs/images/scientia-research.png) |

| SymPy Symbolic Verification Centre | FastAPI v0.2.0 OpenAPI Docs |
| --- | --- |
| ![Verification Centre](docs/images/scientia-verification.png) | ![FastAPI OpenAPI Docs](docs/images/scientia-api-docs.png) |

```mermaid
flowchart TD
    U["Researcher Prompt & Optional Dataset Upload"] -->|"human_approved=true + SHA-256"| O["Multi-Agent Orchestrator"]
    O -->|"Selects Cross-Disciplinary Specialists"| A["100 Scientific Agents"]
    A -->|"Progressive Discovery & Activation"| S["500 Executable Agent Skills"]
    S -->|"JSON Schema Validation"| SB["Isolated Subprocess Sandbox"]
    SB -->|"Deterministic Kernels (SymPy / NumPy / SciPy)"| V["Scientific Integrity Engine"]
    O -->|"Capability Negotiation (Local-First)"| MR["Model Router (Ollama / Indian / Chinese / Global AI)"]
    O -->|"Prior-Art & DOI Lookup"| LC["Literature Connectors (OpenAlex / Europe PMC / Crossref)"]
    LC --> N["Discovery & Novelty Engine"]
    V --> N
    N -->|"SIMILAR_TO_EXISTING | POTENTIALLY_NOVEL | UNKNOWN"| R["Reproducible Report (Markdown / JSON + Provenance + Audit Log)"]
```

---

## Documentation

| Guide | Description |
| --- | --- |
| [Architecture](docs/architecture/README.md) | Orchestrator, Agent Runtime, Skill Runtime, Model Router, and Provenance layers |
| [Installation](docs/installation/README.md) | Python 3.12+ setup, `.env` configuration, and optional PostgreSQL backend |
| [Scientists Guide](docs/scientists/README.md) | AI Co-Scientist workflows, dataset uploads, verification, and report export |
| [Developers Guide](docs/developers/README.md) | Contributing new Agent Skills and specialist Agents |
| [Model Providers](docs/model-providers/README.md) | Local, Indian, Chinese, and Global AI provider setup and capability negotiation |
| [Scientific Integrity](docs/scientific-integrity/README.md) | 9-tier Evidence Categories (A–I) and provenance rules |
| [Security & Sandbox](docs/security/README.md) | Resource-limited subprocess sandbox, permission gates, and secret scanning |
| [REST API Reference](docs/api/README.md) | FastAPI endpoints, OpenAPI docs, and authentication |

---

## Supported AI Model Providers

| Region / Group | Providers | Environment Variables |
| --- | --- | --- |
| **Local (Default)** | `ollama`, `llama_cpp`, `vllm`, `huggingface` | `OLLAMA_BASE_URL`, `LLAMA_CPP_BASE_URL`, `VLLM_BASE_URL` |
| **Indian AI** | `sarvam` (Sarvam AI), `krutrim` (Ola Krutrim) | `SARVAM_API_KEY`, `KRUTRIM_API_KEY` |
| **Chinese AI** | `deepseek` (DeepSeek), `qwen` (Alibaba DashScope), `zhipu` (Zhipu GLM), `moonshot` (Moonshot Kimi), `yi` (01.AI Yi) | `DEEPSEEK_API_KEY`, `QWEN_API_KEY`, `ZHIPU_API_KEY`, `MOONSHOT_API_KEY`, `YI_API_KEY` |
| **Global / Western** | `anthropic` (Claude), `openai`, `google` (Gemini), `mistral`, `groq`, `openrouter` | `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY`, `MISTRAL_API_KEY`, `GROQ_API_KEY`, `OPENROUTER_API_KEY` |

---

## Quick Start

### 1. Installation

```bash
git clone https://github.com/Abiress/aqdi-scientia.git
cd aqdi-scientia
python3.12 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
scientia doctor
```

### 2. Model Configuration (Local, Indian, Chinese, or Global)

```bash
# Offline / Local-First (Ollama, llama.cpp, vLLM)
scientia models detect
scientia models configure --provider ollama --model llama3.2 --license-name "Llama-3.2"

# Indian AI (Sarvam AI / Ola Krutrim)
export SARVAM_API_KEY="your-sarvam-key"
scientia models configure --provider sarvam --model sarvam-m

# Chinese AI (DeepSeek / Qwen / GLM / Kimi / Yi)
export DEEPSEEK_API_KEY="your-deepseek-key"
scientia models configure --provider deepseek --model deepseek-reasoner

# Anthropic Claude / Google Gemini / OpenAI
export ANTHROPIC_API_KEY="your-anthropic-key"
scientia models configure --provider anthropic --model claude-sonnet-4-20250514
```

### 3. CLI, API & Web Dashboard

```bash
# CLI
scientia agents list --discipline physics
scientia skills search "quantum"
scientia research create --title "Thermal Conductivity" --question "Investigate anomalous thermal conductivity in layered crystals."
scientia research run <research_id>
scientia research export <research_id> --format markdown --out report.md
scientia security audit

# FastAPI Server (OpenAPI docs at http://127.0.0.1:8000/docs)
uvicorn interfaces.api.app:app --host 127.0.0.1 --port 8000

# Streamlit Scientific Dashboard
streamlit run interfaces/web/app.py
```

---

## Citation

If you use **AQDI Scientia**, its **100 Scientific Agents**, **500 Agent Skills**, or **AI Co-Scientist** workflows in academic papers, software, or benchmarks, please cite:

### BibTeX

```bibtex
@software{maheshwari2026aqdiscientia,
  author       = {Maheshwari, Abir},
  title        = {{AQDI Scientia: The Open Scientific Agent \& AI Co-Scientist Ecosystem}},
  year         = {2026},
  month        = dec,
  publisher    = {AQDI --- Artificial Quantum Dyson Intelligence},
  version      = {0.2.0},
  license      = {Apache-2.0},
  url          = {https://github.com/Abiress/aqdi-scientia},
  note         = {100 specialised scientific agents and 500 executable Agent Skills with reproducible provenance}
}
```

### APA

> Maheshwari, A. (2026). *AQDI Scientia: The Open Scientific Agent & AI Co-Scientist Ecosystem* (Version 0.2.0) [Computer software]. AQDI — Artificial Quantum Dyson Intelligence. https://github.com/Abiress/aqdi-scientia

Machine-readable citation metadata is available in [CITATION.cff](CITATION.cff).

---

## Versions & Changelog

| Version | Date | Highlights |
| --- | --- | --- |
| **0.2.0** | 2026-12-23 | One-command 20-discipline solver (`scientia solve`, `POST /api/v1/solve`), automatic discipline inference, Discovery & Novelty Engine (`SIMILAR_TO_EXISTING` / `POTENTIALLY_NOVEL` / `UNKNOWN`), permission-gated file uploads, Indian/Chinese/Claude providers, `docs/` guides, and analytical benchmarks |
| **0.1.0** | 2026-12-23 | Initial open-source release with 100 agents, 500 executable skills, sandbox, provenance, CLI, FastAPI, and Streamlit UI |

See [CHANGELOG.md](CHANGELOG.md) for the full release history.

---

## Testing & Security

```bash
pytest tests/ -v
ruff check .
scientia security audit
```

- See [SECURITY.md](SECURITY.md) for strict secret-handling rules and vulnerability reporting.
- AQDI Scientia aims for verifiable execution and reproducible provenance; it does not guarantee 100% correctness or replace peer review.
- No endorsement by any university, scientific institution, government, or AI provider is implied.

## License

Original source code is licensed under the **Apache License 2.0** (see [LICENSE](LICENSE)). Third-party scientific libraries, datasets, and model weights retain their own respective licenses.
