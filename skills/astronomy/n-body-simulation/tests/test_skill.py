"""Unit test for skill: n-body-simulation."""

from core.skill_runtime.registry import SkillRegistry


def test_n_body_simulation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("n-body-simulation")
    assert res["success"] is True
    assert res["validated"] is True
