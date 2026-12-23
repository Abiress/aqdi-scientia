"""Unit test for skill: phase-diagram-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_phase_diagram_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("phase-diagram-analysis")
    assert res["success"] is True
    assert res["validated"] is True
