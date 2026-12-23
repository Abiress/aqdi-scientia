# Guide for Scientists & Researchers

AQDI Scientia acts as an **AI Co-Scientist & Reproducible Execution Environment** across 10 major disciplines and 20 skill categories.

## Typical Workflows
1. **Ask a Research Question**: `scientia research create --title "..." --question "..."` automatically selects specialist agents across disciplines.
2. **Attach Experimental or Observational Data**: Upload CSV, JSON, FASTA, or numeric datasets with explicit approval (`human_approved=true`). Original files are preserved untouched in `workspaces/<id>/inputs/` with SHA-256 hashes.
3. **Execute Deterministic Skills**: Agents run sandboxed `scripts/execute.py` computations and independent `scripts/validate.py` checks.
4. **Verify & Export**: Review Evidence Categories (A–I) and export Markdown or JSON reproducibility reports.
