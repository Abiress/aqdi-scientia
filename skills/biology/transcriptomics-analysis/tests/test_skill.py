"""Unit test for skill: transcriptomics-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_transcriptomics_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("transcriptomics-analysis")
    assert res["success"] is True
    assert res["validated"] is True
