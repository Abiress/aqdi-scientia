---
name: scientific-discovery-portfolio-management
description: Executable Advanced interdisciplinary discovery skill for Scientific Discovery Portfolio Management with schema validation, deterministic computation, and reproducibility checks.
---

# Scientific Discovery Portfolio Management

- **Skill ID**: `scientific-discovery-portfolio-management`
- **Catalogue Number**: 499
- **Category**: Advanced interdisciplinary discovery
- **Version**: 1.0.0
- **License**: Apache-2.0

## Purpose
Provides reproducible, schema-validated Scientific Discovery Portfolio Management workflows for AQDI Scientia agents.

## Instructions
1. Validate input parameters against `schemas/input.schema.json`.
2. Execute `scripts/execute.py` inside the AQDI Scientia sandbox.
3. Verify output invariants with `scripts/validate.py`.
4. Label all computational outputs as `D. Reproducible computational results`.

## Dependencies
- `numpy`, `scipy`, `sympy` (deterministic scientific computing)

## Limitations
- Deterministic computational approximations are bounded by numerical precision and model assumptions.

## Safety
- Never fabricate experimental data or claim peer-reviewed validation without external evidence.
