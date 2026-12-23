"""Scientific Integrity Engine: evidence classification, verification, and secret scanning."""

from __future__ import annotations

import math
import re
from enum import StrEnum
from pathlib import Path
from typing import Any

import sympy as sp
from pydantic import BaseModel, Field


class EvidenceCategory(StrEnum):
    """Mandatory 9-tier scientific evidence classification (A-I)."""

    A_ESTABLISHED_KNOWLEDGE = "A. Established scientific knowledge"
    B_PEER_REVIEWED_EVIDENCE = "B. Peer-reviewed evidence"
    C_PREPRINT_EVIDENCE = "C. Preprint evidence"
    D_REPRODUCIBLE_COMPUTATION = "D. Reproducible computational results"
    E_SIMULATED_RESULTS = "E. Simulated results"
    F_EXPERIMENTAL_MEASUREMENTS = "F. Experimental measurements"
    G_THEORETICAL_DERIVATIONS = "G. Theoretical derivations"
    H_PROPOSED_HYPOTHESES = "H. Proposed hypotheses"
    I_UNVERIFIED_AI_SUGGESTION = "I. Unverified AI-generated suggestions"


class ScientificClaim(BaseModel):
    """A structured scientific claim with provenance and verification status."""

    statement: str
    category: EvidenceCategory
    sources: list[str] = Field(default_factory=list)
    verified: bool = False
    verification_method: str = ""
    uncertainty: str | None = None
    contradictions: list[str] = Field(default_factory=list)


class VerificationResult(BaseModel):
    """Result of an independent mathematical, numerical, or citation check."""

    passed: bool
    method: str
    details: str
    tolerance: float | None = None
    computed_value: Any = None
    expected_value: Any = None


def verify_symbolic_equality(lhs_expr: str, rhs_expr: str) -> VerificationResult:
    """Verify whether two mathematical expressions are symbolically equivalent using SymPy."""
    try:
        lhs = sp.sympify(lhs_expr)
        rhs = sp.sympify(rhs_expr)
        diff = sp.simplify(lhs - rhs)
        passed = diff == 0
        return VerificationResult(
            passed=passed,
            method="sympy.simplify(lhs - rhs) == 0",
            details=f"Simplified difference: {diff}",
            computed_value=str(diff),
            expected_value="0",
        )
    except Exception as exc:
        return VerificationResult(
            passed=False,
            method="sympy.simplify",
            details=f"Symbolic verification failed: {exc}",
        )


def verify_numerical_tolerance(
    computed: float,
    expected: float,
    rel_tol: float = 1e-6,
    abs_tol: float = 1e-9,
) -> VerificationResult:
    """Verify a numerical result against a reference value within tolerance."""
    passed = math.isclose(computed, expected, rel_tol=rel_tol, abs_tol=abs_tol)
    return VerificationResult(
        passed=passed,
        method="math.isclose",
        details=f"computed={computed}, expected={expected}, rel_tol={rel_tol}, abs_tol={abs_tol}",
        tolerance=rel_tol,
        computed_value=computed,
        expected_value=expected,
    )


def validate_doi_format(doi: str) -> bool:
    """Validate basic DOI syntax (10.<registrant>/<suffix>)."""
    return bool(re.match(r"^10\.\d{4,9}/[-._;()/:A-Za-z0-9]+$", doi.strip()))


def validate_claim_integrity(claim: ScientificClaim) -> tuple[bool, list[str]]:
    """Enforce integrity rules on a scientific claim."""
    issues: list[str] = []
    if claim.category in {
        EvidenceCategory.A_ESTABLISHED_KNOWLEDGE,
        EvidenceCategory.B_PEER_REVIEWED_EVIDENCE,
        EvidenceCategory.C_PREPRINT_EVIDENCE,
    } and not claim.sources:
        issues.append("Factual/literature claims must include at least one traceable source.")

    if (
        claim.category == EvidenceCategory.H_PROPOSED_HYPOTHESES
        and claim.verified
    ):
        issues.append("A proposed hypothesis cannot be marked verified without experimental/computational proof.")

    return len(issues) == 0, issues


# Secret scanning patterns for repository security audit
SECRET_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("OpenAI API Key", re.compile(r"sk-[A-Za-z0-9]{20,}")),
    ("Anthropic API Key", re.compile(r"sk-ant-[A-Za-z0-9\-_]{20,}")),
    ("GitHub Token", re.compile(r"(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}")),
    ("Google API Key", re.compile(r"AIza[0-9A-Za-z\-_]{35}")),
    ("Private Key Header", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
    ("AWS Access Key", re.compile(r"AKIA[0-9A-Z]{16}")),
]

FORBIDDEN_FILENAMES: frozenset[str] = frozenset(
    {
        ".env",
        ".env.local",
        ".env.production",
        "id_rsa",
        "id_ed25519",
    }
)


def scan_repository_secrets(root: Path) -> list[dict[str, Any]]:
    """Scan repository files for accidental secrets or forbidden files."""
    findings: list[dict[str, Any]] = []
    skip_dirs = {".git", ".venv", "__pycache__", ".pytest_cache", ".ruff_cache", "workspaces"}

    for path in root.rglob("*"):
        if any(part in skip_dirs for part in path.parts):
            continue
        if not path.is_file():
            continue
        if path.name in FORBIDDEN_FILENAMES:
            findings.append(
                {
                    "file": str(path.relative_to(root)),
                    "issue": f"Forbidden sensitive file '{path.name}' present in repository",
                    "severity": "critical",
                }
            )
            continue
        if path.suffix in {".gguf", ".safetensors", ".bin", ".pt", ".pth", ".pem", ".key"}:
            findings.append(
                {
                    "file": str(path.relative_to(root)),
                    "issue": f"Forbidden binary/weight/key file '{path.name}'",
                    "severity": "high",
                }
            )
            continue
        if path.stat().st_size > 2_000_000:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for label, pattern in SECRET_PATTERNS:
            if pattern.search(text):
                findings.append(
                    {
                        "file": str(path.relative_to(root)),
                        "issue": f"Potential {label} detected",
                        "severity": "critical",
                    }
                )
    return findings
