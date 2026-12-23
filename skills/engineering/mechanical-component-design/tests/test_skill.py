"""Unit test for skill: mechanical-component-design."""

from core.skill_runtime.registry import SkillRegistry


def test_mechanical_component_design() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("mechanical-component-design")
    assert res["success"] is True
    assert res["validated"] is True
