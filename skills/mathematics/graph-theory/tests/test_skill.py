"""Unit test for skill: graph-theory."""

from core.skill_runtime.registry import SkillRegistry


def test_graph_theory() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("graph-theory")
    assert res["success"] is True
    assert res["validated"] is True
