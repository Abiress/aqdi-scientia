"""Unit test for skill: tensor-calculus."""

from core.skill_runtime.registry import SkillRegistry


def test_tensor_calculus() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("tensor-calculus")
    assert res["success"] is True
    assert res["validated"] is True
