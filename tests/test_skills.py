"""Tests for all 500 Agent Skills, progressive discovery, and sandboxed execution."""

from pathlib import Path

from core.database.models import init_db
from core.skill_runtime.registry import SkillRegistry


def test_all_500_skills_registered_and_valid(tmp_path: Path) -> None:
    db_url = f"sqlite:///{tmp_path / 'skills_test.db'}"
    init_db(db_url)
    reg = SkillRegistry(database_url=db_url)
    skills = reg.list_skills()
    assert len(skills) == 500

    ids = [s.skill_id for s in skills]
    numbers = [s.number for s in skills]
    assert len(set(ids)) == 500
    assert numbers == list(range(1, 501))

    categories = {}
    for s in skills:
        categories[s.category_folder] = categories.get(s.category_folder, 0) + 1
    assert len(categories) == 20
    assert all(count == 25 for count in categories.values())


def test_all_500_skill_manifests_valid() -> None:
    reg = SkillRegistry()
    for s in reg.list_skills():
        ok, errs = reg.validate_skill_directory(s.skill_id)
        assert ok, f"Skill {s.skill_id} failed validation: {errs}"


def test_skill_install_remove_and_execute(tmp_path: Path) -> None:
    db_url = f"sqlite:///{tmp_path / 'install_test.db'}"
    init_db(db_url)
    reg = SkillRegistry(database_url=db_url)

    inst = reg.install_skill("quantum-mechanics")
    assert inst["installed"] is True
    assert "quantum-mechanics" in reg.list_installed_skills()

    res_qm = reg.execute_skill("quantum-mechanics", {"alpha": 1.0, "beta": 0.0})
    assert res_qm["success"] is True
    assert res_qm["validated"] is True
    assert res_qm["output"]["metrics"]["prob_0"] == 1.0

    res_math = reg.execute_skill("symbolic-mathematics", {"expression": "x**3"})
    assert res_math["success"] is True
    assert res_math["output"]["metrics"]["derivative"] == "3*x**2"

    res_dna = reg.execute_skill("dna-sequence-analysis", {"sequence": "GGCC"})
    assert res_dna["success"] is True
    assert res_dna["output"]["metrics"]["gc_content_percent"] == 100.0

    res_c14 = reg.execute_skill("radiocarbon-dating-interpretation", {"c14_fraction_remaining": 0.5})
    assert res_c14["success"] is True
    assert res_c14["output"]["metrics"]["radiocarbon_age_years_bp"] == 5730.0

    res_env = reg.execute_skill("carbon-footprint-analysis", {"co2_ppm": 280.0, "co2_ref_ppm": 280.0})
    assert res_env["success"] is True
    assert res_env["output"]["metrics"]["radiative_forcing_w_m2"] == 0.0

    rem = reg.remove_skill("quantum-mechanics")
    assert rem["removed"] is True
    assert "quantum-mechanics" not in reg.list_installed_skills()
