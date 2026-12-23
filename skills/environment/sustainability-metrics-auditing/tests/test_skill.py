"""Unit test for skill: sustainability-metrics-auditing."""

from core.skill_runtime.registry import SkillRegistry


def test_sustainability_metrics_auditing() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("sustainability-metrics-auditing")
    assert res["success"] is True
    assert res["validated"] is True
