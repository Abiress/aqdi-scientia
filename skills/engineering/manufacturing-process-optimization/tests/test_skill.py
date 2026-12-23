"""Unit test for skill: manufacturing-process-optimization."""

from core.skill_runtime.registry import SkillRegistry


def test_manufacturing_process_optimization() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("manufacturing-process-optimization")
    assert res["success"] is True
    assert res["validated"] is True
