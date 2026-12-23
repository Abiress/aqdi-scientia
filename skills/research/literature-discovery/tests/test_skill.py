"""Unit test for skill: literature-discovery."""

from core.skill_runtime.registry import SkillRegistry


def test_literature_discovery() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("literature-discovery")
    assert res["success"] is True
    assert res["validated"] is True
