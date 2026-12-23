"""Unit test for skill: materials-spectroscopy."""

from core.skill_runtime.registry import SkillRegistry


def test_materials_spectroscopy() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("materials-spectroscopy")
    assert res["success"] is True
    assert res["validated"] is True
