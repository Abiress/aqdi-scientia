"""Unit test for skill: manuscript-digitization."""

from core.skill_runtime.registry import SkillRegistry


def test_manuscript_digitization() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("manuscript-digitization")
    assert res["success"] is True
    assert res["validated"] is True
