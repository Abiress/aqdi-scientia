"""Unit test for skill: biomedical-research-reproducibility."""

from core.skill_runtime.registry import SkillRegistry


def test_biomedical_research_reproducibility() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("biomedical-research-reproducibility")
    assert res["success"] is True
    assert res["validated"] is True
