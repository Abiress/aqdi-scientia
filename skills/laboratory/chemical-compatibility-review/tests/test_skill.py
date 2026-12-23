"""Unit test for skill: chemical-compatibility-review."""

from core.skill_runtime.registry import SkillRegistry


def test_chemical_compatibility_review() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("chemical-compatibility-review")
    assert res["success"] is True
    assert res["validated"] is True
