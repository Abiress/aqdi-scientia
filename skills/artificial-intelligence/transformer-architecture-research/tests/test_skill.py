"""Unit test for skill: transformer-architecture-research."""

from core.skill_runtime.registry import SkillRegistry


def test_transformer_architecture_research() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("transformer-architecture-research")
    assert res["success"] is True
    assert res["validated"] is True
