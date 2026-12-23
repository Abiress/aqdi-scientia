"""Unit test for skill: reproducibility-checklist."""

from core.skill_runtime.registry import SkillRegistry


def test_reproducibility_checklist() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("reproducibility-checklist")
    assert res["success"] is True
    assert res["validated"] is True
