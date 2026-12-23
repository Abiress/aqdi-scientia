"""Unit test for skill: laboratory-inventory-management."""

from core.skill_runtime.registry import SkillRegistry


def test_laboratory_inventory_management() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("laboratory-inventory-management")
    assert res["success"] is True
    assert res["validated"] is True
