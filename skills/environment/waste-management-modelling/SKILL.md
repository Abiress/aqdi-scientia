---
name: waste-management-modelling
description: Executable Environment and climate science skill for Waste Management Modelling with schema validation, deterministic computation, and reproducibility checks.
---

# Waste Management Modelling

- **Skill ID**: `waste-management-modelling`
- **Catalogue Number**: 290
- **Category**: Environment and climate science
- **Version**: 1.0.0
- **License**: Apache-2.0

## Purpose
Provides reproducible, schema-validated Waste Management Modelling workflows for AQDI Scientia agents.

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
