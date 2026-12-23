"""Unit test for skill: open-science-compliance."""

from core.skill_runtime.registry import SkillRegistry


def test_open_science_compliance() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("open-science-compliance")
    assert res["success"] is True
    assert res["validated"] is True
