"""Unit test for skill: scientific-python-computing."""

from core.skill_runtime.registry import SkillRegistry


def test_scientific_python_computing() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("scientific-python-computing")
    assert res["success"] is True
    assert res["validated"] is True
