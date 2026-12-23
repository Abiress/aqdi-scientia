---
name: lagrangian-mechanics
description: Executable Physics skill for Lagrangian Mechanics with schema validation, deterministic computation, and reproducibility checks.
---

# Lagrangian Mechanics

- **Skill ID**: `lagrangian-mechanics`
- **Catalogue Number**: 002
- **Category**: Physics
- **Version**: 1.0.0
- **License**: Apache-2.0

## Purpose
Provides reproducible, schema-validated Lagrangian Mechanics workflows for AQDI Scientia agents.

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
