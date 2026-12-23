---
name: experimental-data-capture
description: Executable Laboratory and experimental sciences skill for Experimental Data Capture with schema validation, deterministic computation, and reproducibility checks.
---

# Experimental Data Capture

- **Skill ID**: `experimental-data-capture`
- **Catalogue Number**: 455
- **Category**: Laboratory and experimental sciences
- **Version**: 1.0.0
- **License**: Apache-2.0

## Purpose
Provides reproducible, schema-validated Experimental Data Capture workflows for AQDI Scientia agents.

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
