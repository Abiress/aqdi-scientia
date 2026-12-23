"""Unit test for skill: gene-expression-analysis."""

from core.skill_runtime.registry import SkillRegistry


def test_gene_expression_analysis() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("gene-expression-analysis")
    assert res["success"] is True
    assert res["validated"] is True
