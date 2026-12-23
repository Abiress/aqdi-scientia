---
name: physical-law-consistency-analysis
description: Executable Advanced interdisciplinary discovery skill for Physical Law Consistency Analysis with schema validation, deterministic computation, and reproducibility checks.
---

# Physical Law Consistency Analysis

- **Skill ID**: `physical-law-consistency-analysis`
- **Catalogue Number**: 482
- **Category**: Advanced interdisciplinary discovery
- **Version**: 1.0.0
- **License**: Apache-2.0

## Purpose
Provides reproducible, schema-validated Physical Law Consistency Analysis workflows for AQDI Scientia agents.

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
