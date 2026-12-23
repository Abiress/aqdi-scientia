"""Unit test for skill: nanomaterial-characterization."""

from core.skill_runtime.registry import SkillRegistry


def test_nanomaterial_characterization() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("nanomaterial-characterization")
    assert res["success"] is True
    assert res["validated"] is True
