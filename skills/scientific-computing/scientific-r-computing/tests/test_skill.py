"""Unit test for skill: scientific-r-computing."""

from core.skill_runtime.registry import SkillRegistry


def test_scientific_r_computing() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("scientific-r-computing")
    assert res["success"] is True
    assert res["validated"] is True
