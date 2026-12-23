"""Unit test for skill: newtonian-dynamics."""

from core.skill_runtime.registry import SkillRegistry


def test_newtonian_dynamics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("newtonian-dynamics")
    assert res["success"] is True
    assert res["validated"] is True
