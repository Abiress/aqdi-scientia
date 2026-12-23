"""Unit test for skill: abstract-algebra."""

from core.skill_runtime.registry import SkillRegistry


def test_abstract_algebra() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("abstract-algebra")
    assert res["success"] is True
    assert res["validated"] is True
