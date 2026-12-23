"""Unit test for skill: renewable-resource-assessment."""

from core.skill_runtime.registry import SkillRegistry


def test_renewable_resource_assessment() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("renewable-resource-assessment")
    assert res["success"] is True
    assert res["validated"] is True
