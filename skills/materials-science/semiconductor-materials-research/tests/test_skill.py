"""Unit test for skill: semiconductor-materials-research."""

from core.skill_runtime.registry import SkillRegistry


def test_semiconductor_materials_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("semiconductor-materials-research")
    assert res["success"] is True
    assert res["validated"] is True
