"""Unit test for skill: laboratory-audit-preparation."""

from core.skill_runtime.registry import SkillRegistry


def test_laboratory_audit_preparation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("laboratory-audit-preparation")
    assert res["success"] is True
    assert res["validated"] is True
