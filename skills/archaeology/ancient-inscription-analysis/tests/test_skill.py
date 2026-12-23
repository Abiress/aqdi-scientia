"""Unit test for skill: ancient-inscription-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_ancient_inscription_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("ancient-inscription-analysis")
    assert res["success"] is True
    assert res["validated"] is True
