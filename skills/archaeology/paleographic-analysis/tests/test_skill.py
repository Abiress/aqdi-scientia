"""Unit test for skill: paleographic-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_paleographic_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("paleographic-analysis")
    assert res["success"] is True
    assert res["validated"] is True
