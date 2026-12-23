"""Unit test for skill: shor-algorithm-research."""

from core.skill_runtime.registry import SkillRegistry


def test_shor_algorithm_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("shor-algorithm-research")
    assert res["success"] is True
    assert res["validated"] is True
