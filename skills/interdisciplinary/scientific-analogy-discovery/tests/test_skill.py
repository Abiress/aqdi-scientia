"""Unit test for skill: scientific-analogy-discovery."""

from core.skill_runtime.registry import SkillRegistry


def test_scientific_analogy_discovery() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("scientific-analogy-discovery")
    assert res["success"] is True
    assert res["validated"] is True
