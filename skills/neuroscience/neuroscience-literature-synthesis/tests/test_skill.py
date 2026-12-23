"""Unit test for skill: neuroscience-literature-synthesis."""

from core.skill_runtime.registry import SkillRegistry


def test_neuroscience_literature_synthesis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("neuroscience-literature-synthesis")
    assert res["success"] is True
    assert res["validated"] is True
