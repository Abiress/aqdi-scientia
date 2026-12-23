"""Unit test for skill: epigraphic-data-extraction."""

from core.skill_runtime.registry import SkillRegistry


def test_epigraphic_data_extraction() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("epigraphic-data-extraction")
    assert res["success"] is True
    assert res["validated"] is True
