"""Unit test for skill: resource-allocation-optimization."""

from core.skill_runtime.registry import SkillRegistry


def test_resource_allocation_optimization() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("resource-allocation-optimization")
    assert res["success"] is True
    assert res["validated"] is True
