"""Unit test for skill: materials-discovery."""

from core.skill_runtime.registry import SkillRegistry


def test_materials_discovery() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("materials-discovery")
    assert res["success"] is True
    assert res["validated"] is True
