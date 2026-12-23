"""Unit test for skill: materials-database-integration."""

from core.skill_runtime.registry import SkillRegistry


def test_materials_database_integration() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("materials-database-integration")
    assert res["success"] is True
    assert res["validated"] is True
