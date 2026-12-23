"""Unit test for skill: mineral-identification."""

from core.skill_runtime.registry import SkillRegistry


def test_mineral_identification() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("mineral-identification")
    assert res["success"] is True
    assert res["validated"] is True
