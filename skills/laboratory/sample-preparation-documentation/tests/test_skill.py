"""Unit test for skill: sample-preparation-documentation."""

from core.skill_runtime.registry import SkillRegistry


def test_sample_preparation_documentation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("sample-preparation-documentation")
    assert res["success"] is True
    assert res["validated"] is True
