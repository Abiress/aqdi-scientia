# AQDI Scientia Architecture

AQDI Scientia separates **reasoning models** (replaceable providers), **specialist roles** (100 scientific agents), **executable capabilities** (500 Agent Skills), and **verification & provenance** (Scientific Integrity Engine).

## Core Layers

1. **Command & Orchestration (`core/orchestrator/engine.py`)**: Decomposes research questions, selects cross-disciplinary agents, exchanges structured `AgentMessage` payloads, and tracks workspace state in SQLAlchemy (`sqlite` or `postgresql`).
2. **Agent Runtime (`core/agent_runtime/registry.py`)**: Loads 100 domain-specific agent profiles (`agents/registry.json`) with required/optional skills, tool lists, permission profiles, and verification strategies.
3. **Skill Runtime (`core/skill_runtime/registry.py`)**: Implements progressive discovery (`skills/registry.json` metadata first, full `SKILL.md` and schemas loaded only on activation) and sandboxed execution (`core/sandbox/runner.py`).
4. **Model Router (`core/model_router/router.py`)**: Local-first, provider-independent routing across local servers (`ollama`, `llama_cpp`, `vllm`, `huggingface`), Indian AI (`sarvam`, `krutrim`), Chinese AI (`deepseek`, `qwen`, `zhipu`, `moonshot`, `yi`), and global AI (`anthropic`, `openai`, `google`, `mistral`, `groq`, `openrouter`).
5. **Scientific Integrity & Provenance (`core/verification/integrity.py`, `core/provenance/tracker.py`)**: Classifies every output into Evidence Categories A–I, verifies symbolic/numerical results, hashes datasets with SHA-256, and records software versions.
