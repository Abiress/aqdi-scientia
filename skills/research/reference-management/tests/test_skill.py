"""Unit test for skill: reference-management."""

from core.skill_runtime.registry import SkillRegistry


def test_reference_management() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("reference-management")
    assert res["success"] is True
    assert res["validated"] is True
