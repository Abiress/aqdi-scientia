"""Unit test for skill: scientific-knowledge-graph-construction."""

from core.skill_runtime.registry import SkillRegistry


def test_scientific_knowledge_graph_construction() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("scientific-knowledge-graph-construction")
    assert res["success"] is True
    assert res["validated"] is True
