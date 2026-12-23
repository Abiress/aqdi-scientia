"""Unit test for skill: condensed-matter-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_condensed_matter_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("condensed-matter-modelling")
    assert res["success"] is True
    assert res["validated"] is True
