"""Unit test for skill: neural-architecture-search."""

from core.skill_runtime.registry import SkillRegistry


def test_neural_architecture_search() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("neural-architecture-search")
    assert res["success"] is True
    assert res["validated"] is True
