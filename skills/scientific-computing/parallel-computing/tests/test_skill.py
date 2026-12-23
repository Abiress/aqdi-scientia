"""Unit test for skill: parallel-computing."""

from core.skill_runtime.registry import SkillRegistry


def test_parallel_computing() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("parallel-computing")
    assert res["success"] is True
    assert res["validated"] is True
