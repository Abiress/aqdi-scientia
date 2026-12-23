"""Unit test for skill: literature-screening."""

from core.skill_runtime.registry import SkillRegistry


def test_literature_screening() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("literature-screening")
    assert res["success"] is True
    assert res["validated"] is True
