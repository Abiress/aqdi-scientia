"""Unit test for skill: cultural-heritage-documentation."""

from core.skill_runtime.registry import SkillRegistry


def test_cultural_heritage_documentation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("cultural-heritage-documentation")
    assert res["success"] is True
    assert res["validated"] is True
