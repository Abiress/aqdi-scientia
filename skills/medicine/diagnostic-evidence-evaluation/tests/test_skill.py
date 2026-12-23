"""Unit test for skill: diagnostic-evidence-evaluation."""

from core.skill_runtime.registry import SkillRegistry


def test_diagnostic_evidence_evaluation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("diagnostic-evidence-evaluation")
    assert res["success"] is True
    assert res["validated"] is True
