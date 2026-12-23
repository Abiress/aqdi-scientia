# Changelog

## [0.2.0] - 2026-12-23
- Added one-command, all-fields discovery solver (`scientia solve` CLI and `POST /api/v1/solve`) plus automatic 20-discipline project inference (`AgentRegistry.infer_disciplines`).
- Added Discovery & Novelty Assessment Engine (`SIMILAR_TO_EXISTING`, `POTENTIALLY_NOVEL`, `UNKNOWN_INSUFFICIENT_EVIDENCE`) and `POST /api/v1/discovery/novelty`.
- Added permission-gated file upload (`POST /api/v1/research/{id}/upload`) with SHA-256 dataset provenance and Markdown/JSON export (`GET /api/v1/research/{id}/export`).
- Added Indian AI (`sarvam`, `krutrim`), Chinese AI (`deepseek`, `qwen`, `zhipu`, `moonshot`, `yi`), and updated Claude (`anthropic`) & global providers (`mistral`, `groq`) with `GET /api/v1/models/providers`.
- Upgraded all 100 agents with domain-specific skill mappings (`v1.1.0`) and expanded deterministic kernels across all 20 skill categories.
- Added full `docs/` guides, subpackage `__init__.py` files, Mermaid workflow flowchart, and commercial/analytical benchmark tests (`tests/test_commercial_readiness.py`).

## [0.1.0] - 2026-12-23
- Initial open-source release of AQDI Scientia.
- 100 specialised scientific agents across 10 disciplines.
- 500 modular Agent Skills across 20 categories.
- Core orchestrator, sandbox, provenance, and scientific integrity engine.
- Provider-independent model router, `scientia` CLI, FastAPI REST API, and Streamlit Scientific Dashboard.
