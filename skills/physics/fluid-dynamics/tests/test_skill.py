"""Unit test for skill: fluid-dynamics."""

from core.skill_runtime.registry import SkillRegistry


def test_fluid_dynamics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("fluid-dynamics")
    assert res["success"] is True
    assert res["validated"] is True
