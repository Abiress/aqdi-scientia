"""Unit test for skill: grover-algorithm-research."""

from core.skill_runtime.registry import SkillRegistry


def test_grover_algorithm_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("grover-algorithm-research")
    assert res["success"] is True
    assert res["validated"] is True
