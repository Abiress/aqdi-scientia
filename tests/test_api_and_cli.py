"""Tests for FastAPI endpoints, offline model router, and CLI."""

from pathlib import Path

from fastapi.testclient import TestClient
from typer.testing import CliRunner

from core.config.settings import reset_settings
from core.database.models import init_db
from core.model_router.router import ModelRouter
from interfaces.api.app import app
from interfaces.cli.main import app as cli_app


def test_fastapi_endpoints_end_to_end(tmp_path: Path, monkeypatch) -> None:
    db_url = f"sqlite:///{tmp_path / 'api_test.db'}"
    monkeypatch.setenv("SCIENTIA_DATABASE_URL", db_url)
    reset_settings()
    init_db(db_url)

    client = TestClient(app)
    assert client.get("/api/v1/health").status_code == 200

    agents_resp = client.get("/api/v1/agents")
    assert agents_resp.status_code == 200
    assert agents_resp.json()["total"] == 100

    skills_resp = client.get("/api/v1/skills")
    assert skills_resp.status_code == 200
    assert skills_resp.json()["total"] == 500

    create_resp = client.post(
        "/api/v1/research",
        json={"title": "Genomics Upload Test", "question": "Analyze DNA sequence GC content"},
    )
    assert create_resp.status_code == 200
    res_id = create_resp.json()["id"]

    # Permission check: uploading without human_approved=true must be blocked (403)
    blocked_upload = client.post(
        f"/api/v1/research/{res_id}/upload",
        files={"file": ("sample.fasta", b">seq1\nGGCCGGCC\n", "text/plain")},
        data={"human_approved": "false"},
    )
    assert blocked_upload.status_code == 403

    # Permission check: uploading with human_approved=true succeeds and records SHA-256
    ok_upload = client.post(
        f"/api/v1/research/{res_id}/upload",
        files={"file": ("sample.fasta", b">seq1\nGGCCGGCC\n", "text/plain")},
        data={"human_approved": "true"},
    )
    assert ok_upload.status_code == 200
    assert ok_upload.json()["hints"]["sequence"] == "GGCCGGCC"

    exec_resp = client.post(f"/api/v1/research/{res_id}/execute")
    assert exec_resp.status_code == 200
    assert exec_resp.json()["status"] == "completed"
    assert len(exec_resp.json()["provenance"]["datasets"]) == 1

    export_md = client.get(f"/api/v1/research/{res_id}/export?fmt=markdown")
    assert export_md.status_code == 200
    assert "Genomics Upload Test" in export_md.text

    ver_resp = client.post(
        "/api/v1/verification",
        json={"mode": "symbolic", "lhs": "sin(x)**2 + cos(x)**2", "rhs": "1"},
    )
    assert ver_resp.status_code == 200
    assert ver_resp.json()["passed"] is True

    nov_resp = client.post(
        "/api/v1/discovery/novelty",
        json={
            "question": "Quantum spin liquid entanglement entropy",
            "computational_support": True,
            "local_reference_titles": ["Quantum spin liquid entanglement entropy scaling"],
        },
    )
    assert nov_resp.status_code == 200
    assert nov_resp.json()["verdict"] == "SIMILAR_TO_EXISTING"

    solve_resp = client.post(
        "/api/v1/solve",
        json={
            "command": "Discover cross-disciplinary scaling laws in quantum thermal transport",
            "all_fields": True,
            "local_reference_titles": ["Classical Newtonian mechanics"],
        },
    )
    assert solve_resp.status_code == 200
    solve_data = solve_resp.json()
    assert solve_data["status"] == "completed"
    assert len(solve_data["activated_skills"]) == 20
    assert "novelty_assessment" in solve_data["results"]

    status_resp = client.get("/api/v1/system/status")
    assert status_resp.status_code == 200
    assert status_resp.json()["agents_registered"] == 100
    assert status_resp.json()["skills_registered"] == 500

    indian_resp = client.get("/api/v1/models/providers?group=indian")
    assert indian_resp.status_code == 200
    assert {p["provider"] for p in indian_resp.json()["providers"]} == {"sarvam", "krutrim"}

    chinese_resp = client.get("/api/v1/models/providers?group=chinese")
    assert chinese_resp.status_code == 200
    assert {p["provider"] for p in chinese_resp.json()["providers"]} == {
        "deepseek", "qwen", "zhipu", "moonshot", "yi"
    }

    global_resp = client.get("/api/v1/models/providers?group=global")
    assert global_resp.status_code == 200
    assert "anthropic" in {p["provider"] for p in global_resp.json()["providers"]}


def test_offline_mode_disables_online_providers(monkeypatch) -> None:
    monkeypatch.setenv("SCIENTIA_OFFLINE_MODE", "true")
    monkeypatch.setenv("OPENAI_API_KEY", "dummy-not-used-offline")
    monkeypatch.setenv("SARVAM_API_KEY", "dummy-not-used-offline")
    monkeypatch.setenv("DEEPSEEK_API_KEY", "dummy-not-used-offline")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "dummy-not-used-offline")
    reset_settings()
    avail = ModelRouter().detect_available_providers()
    assert avail["openai"] is False
    assert avail["anthropic"] is False
    assert avail["google"] is False
    assert avail["sarvam"] is False
    assert avail["deepseek"] is False
    reset_settings()


def test_cli_commands() -> None:
    runner = CliRunner()
    assert runner.invoke(cli_app, ["doctor"]).exit_code == 0
    assert runner.invoke(cli_app, ["skills", "validate"]).exit_code == 0
    assert runner.invoke(cli_app, ["security", "audit"]).exit_code == 0
    res = runner.invoke(cli_app, ["agents", "info", "quantum-physicist"])
    assert res.exit_code == 0
    assert "quantum-physicist" in res.stdout

    solve_cli = runner.invoke(cli_app, ["solve", "Analyze quantum mechanics state"])
    assert solve_cli.exit_code == 0
    assert "Solved Research" in solve_cli.stdout
