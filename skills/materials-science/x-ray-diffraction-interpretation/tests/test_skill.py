"""Unit test for skill: x-ray-diffraction-interpretation."""

from core.skill_runtime.registry import SkillRegistry


def test_x_ray_diffraction_interpretation() -> None:
    reg = SkillRegistry()
    res = reg.execute_skill("x-ray-diffraction-interpretation")
    assert res["success"] is True
    assert res["validated"] is True
