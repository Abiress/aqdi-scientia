"""Unit test for skill: cell-biology-research."""

from core.skill_runtime.registry import SkillRegistry


def test_cell_biology_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("cell-biology-research")
    assert res["success"] is True
    assert res["validated"] is True
