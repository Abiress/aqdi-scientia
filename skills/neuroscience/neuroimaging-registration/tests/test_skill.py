"""Unit test for skill: neuroimaging-registration."""

from core.skill_runtime.registry import SkillRegistry


def test_neuroimaging_registration() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("neuroimaging-registration")
    assert res["success"] is True
    assert res["validated"] is True
