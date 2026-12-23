"""Unit test for skill: queuing-theory-modelling."""

from core.skill_runtime.registry import SkillRegistry


def test_queuing_theory_modelling() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("queuing-theory-modelling")
    assert res["success"] is True
    assert res["validated"] is True
