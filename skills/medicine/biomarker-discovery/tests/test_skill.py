"""Unit test for skill: biomarker-discovery."""

from core.skill_runtime.registry import SkillRegistry


def test_biomarker_discovery() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("biomarker-discovery")
    assert res["success"] is True
    assert res["validated"] is True
