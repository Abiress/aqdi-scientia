"""Unit test for skill: synthetic-biology-design."""

from core.skill_runtime.registry import SkillRegistry


def test_synthetic_biology_design() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("synthetic-biology-design")
    assert res["success"] is True
    assert res["validated"] is True
