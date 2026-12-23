"""Unit test for skill: nmr-spectrum-interpretation."""

from core.skill_runtime.registry import SkillRegistry


def test_nmr_spectrum_interpretation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("nmr-spectrum-interpretation")
    assert res["success"] is True
    assert res["validated"] is True
