"""Unit test for skill: ml-reproducibility-auditing."""

from core.skill_runtime.registry import SkillRegistry


def test_ml_reproducibility_auditing() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("ml-reproducibility-auditing")
    assert res["success"] is True
    assert res["validated"] is True
