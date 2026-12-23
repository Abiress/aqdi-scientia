"""Unit test for skill: biological-sample-data-governance."""

from core.skill_runtime.registry import SkillRegistry


def test_biological_sample_data_governance() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("biological-sample-data-governance")
    assert res["success"] is True
    assert res["validated"] is True
