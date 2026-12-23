"""Tests for scientific integrity, permissions, sandbox, and secret scanning."""

from core.config.settings import get_settings, reset_settings
from core.orchestrator.engine import MultiAgentOrchestrator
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
from core.verification.novelty import NoveltyVerdict, assess_discovery_novelty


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


def test_discovery_novelty_verdicts(monkeypatch) -> None:
    monkeypatch.setenv("SCIENTIA_OFFLINE_MODE", "true")
    reset_settings()

    # 1. Offline with no references -> UNKNOWN ("I don't know")
    unknown = assess_discovery_novelty("Anomalous phonon transport in twisted bilayer graphene")
    assert unknown.verdict == NoveltyVerdict.UNKNOWN_INSUFFICIENT_EVIDENCE

    # 2. Matches existing reference -> SIMILAR_TO_EXISTING
    similar = assess_discovery_novelty(
        "Anomalous phonon transport in twisted bilayer graphene",
        computational_support=True,
        local_reference_titles=["Anomalous phonon transport in twisted bilayer graphene crystals"],
    )
    assert similar.verdict == NoveltyVerdict.SIMILAR_TO_EXISTING
    assert similar.max_similarity >= 0.35

    # 3. Low similarity + validated computation -> POTENTIALLY_NOVEL
    novel = assess_discovery_novelty(
        "Topological magnon Hall conductivity in kagome antiferromagnets",
        computational_support=True,
        local_reference_titles=["Classical Newtonian orbit perturbations in binary stars"],
    )
    assert novel.verdict == NoveltyVerdict.POTENTIALLY_NOVEL
    reset_settings()


def test_execute_research_offline_synthesis_fallback(monkeypatch, tmp_path) -> None:
    monkeypatch.setenv("SCIENTIA_OFFLINE_MODE", "true")
    reset_settings()

    db_url = f"sqlite:///{tmp_path / 'orchestrator_test.db'}"
    orchestrator = MultiAgentOrchestrator(database_url=db_url)
    proj = orchestrator.create_research(
        title="Offline synthesis fallback test",
        question="Calculate symbolic integral of x**2 and summarize",
    )
    result = orchestrator.execute_research(proj["id"], use_llm=True)

    assert result["status"] == "completed"
    synthesis = result["results"]["synthesis"]
    assert synthesis["mode"] == "deterministic_fallback"
    assert synthesis["provider"] == "deterministic"
    assert synthesis["summary"]
    reset_settings()
