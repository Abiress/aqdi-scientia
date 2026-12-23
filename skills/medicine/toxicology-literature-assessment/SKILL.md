---
name: toxicology-literature-assessment
description: Executable Medicine and biomedical research skill for Toxicology Literature Assessment with schema validation, deterministic computation, and reproducibility checks.
---

# Toxicology Literature Assessment

- **Skill ID**: `toxicology-literature-assessment`
- **Catalogue Number**: 113
- **Category**: Medicine and biomedical research
- **Version**: 1.0.0
- **License**: Apache-2.0

## Purpose
Provides reproducible, schema-validated Toxicology Literature Assessment workflows for AQDI Scientia agents.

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
