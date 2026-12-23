"""Unit test for skill: comparative-genomics."""

from core.skill_runtime.registry import SkillRegistry


def test_comparative_genomics() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("comparative-genomics")
    assert res["success"] is True
    assert res["validated"] is True
