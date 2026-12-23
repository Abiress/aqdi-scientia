"""Unit test for skill: matrix-decomposition."""

from core.skill_runtime.registry import SkillRegistry


def test_matrix_decomposition() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("matrix-decomposition")
    assert res["success"] is True
    assert res["validated"] is True
