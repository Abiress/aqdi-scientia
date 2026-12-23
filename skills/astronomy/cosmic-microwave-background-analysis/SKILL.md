---
name: cosmic-microwave-background-analysis
description: Executable Astronomy and astrophysics skill for Cosmic Microwave Background Analysis with schema validation, deterministic computation, and reproducibility checks.
---

# Cosmic Microwave Background Analysis

- **Skill ID**: `cosmic-microwave-background-analysis`
- **Catalogue Number**: 138
- **Category**: Astronomy and astrophysics
- **Version**: 1.0.0
- **License**: Apache-2.0

## Purpose
Provides reproducible, schema-validated Cosmic Microwave Background Analysis workflows for AQDI Scientia agents.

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
