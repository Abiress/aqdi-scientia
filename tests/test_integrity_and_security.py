"""Tests for scientific integrity, permissions, sandbox, and secret scanning."""

from core.config.settings import get_settings
from core.permissions.policy import PermissionProfile, PermissionScope, check_permission
from core.verification.integrity import (
    EvidenceCategory,
    ScientificClaim,
    scan_repository_secrets,
    validate_claim_integrity,
    validate_doi_format,
    verify_numerical_tolerance,
    verify_symbolic_equality,
)


def test_symbolic_and_numerical_verification() -> None:
    sym_ok = verify_symbolic_equality("(x + 1)**2", "x**2 + 2*x + 1")
    assert sym_ok.passed is True

    sym_fail = verify_symbolic_equality("(x + 1)**2", "x**2 + 1")
    assert sym_fail.passed is False

    num_ok = verify_numerical_tolerance(3.14159265, 3.1415926535, rel_tol=1e-6)
    assert num_ok.passed is True


def test_claim_integrity_and_doi_validation() -> None:
    bad_lit_claim = ScientificClaim(
        statement="Water boils at 100 C at 1 atm.",
        category=EvidenceCategory.B_PEER_REVIEWED_EVIDENCE,
        sources=[],
    )
    ok, issues = validate_claim_integrity(bad_lit_claim)
    assert ok is False
    assert len(issues) == 1

    bad_hyp = ScientificClaim(
        statement="Room temperature superconductor exists.",
        category=EvidenceCategory.H_PROPOSED_HYPOTHESES,
        verified=True,
    )
    ok_h, _ = validate_claim_integrity(bad_hyp)
    assert ok_h is False

    assert validate_doi_format("10.1038/nature12373") is True
    assert validate_doi_format("not-a-doi") is False


def test_permission_enforcement_blocks_autonomous_lab_equipment() -> None:
    profile = PermissionProfile()
    decision = check_permission(profile, PermissionScope.LAB_EQUIPMENT, human_approved=False)
    assert decision.allowed is False
    assert decision.requires_human_approval is True

    decision_ok = check_permission(profile, PermissionScope.EXECUTE_SANDBOX, human_approved=False)
    assert decision_ok.allowed is True


def test_repository_has_no_secrets() -> None:
    findings = scan_repository_secrets(get_settings().project_root)
    assert findings == [], f"Secret scan findings: {findings}"
