"""AQDI Scientia CLI (`scientia`)."""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from core.agent_runtime.registry import AgentRegistry
from core.config.settings import get_settings
from core.database.models import init_db
from core.model_router.router import ModelRouter
from core.orchestrator.engine import MultiAgentOrchestrator
from core.skill_runtime.registry import SkillRegistry
from core.tool_registry.registry import detect_scientific_tools
from core.verification.integrity import scan_repository_secrets

app = typer.Typer(
    name="scientia",
    help="AQDI Scientia — Every Discipline. Every Discovery. One Scientific Intelligence.",
    no_args_is_help=True,
)
agents_app = typer.Typer(help="Manage specialised scientific agents.")
skills_app = typer.Typer(help="Manage modular Agent Skills.")
models_app = typer.Typer(help="Manage local and online AI model providers.")
tools_app = typer.Typer(help="Inspect scientific software tools.")
research_app = typer.Typer(help="Create, execute, and export research workspaces.")
benchmark_app = typer.Typer(help="Run scientific computation benchmarks.")
security_app = typer.Typer(help="Run security and secret-scanning audits.")

app.add_typer(agents_app, name="agents")
app.add_typer(skills_app, name="skills")
app.add_typer(models_app, name="models")
app.add_typer(tools_app, name="tools")
app.add_typer(research_app, name="research")
app.add_typer(benchmark_app, name="benchmark")
app.add_typer(security_app, name="security")

console = Console()


@app.command()
def solve(
    command: str = typer.Argument(..., help="Any scientific question, discovery goal, or research command"),
    all_fields: bool = typer.Option(False, "--all-fields", help="Engage specialists from all 10 scientific disciplines"),
    file: Path | None = typer.Option(None, "--file", help="Optional dataset file (CSV, JSON, FASTA, TXT)"),
    approve_file: bool = typer.Option(False, "--approve-file", help="Explicitly approve uploading and processing --file"),
    out: Path | None = typer.Option(None, "--out", help="Optional Markdown report output path"),
) -> None:
    """Solve, discover, and update a research workspace from a single command."""
    init_db()
    orch = MultiAgentOrchestrator()
    try:
        res = orch.solve_command(
            command=command,
            all_fields=all_fields,
            file_path=file,
            human_approved_file=approve_file,
        )
    except PermissionError as exc:
        console.print(f"[red]Permission required:[/red] {exc}")
        raise typer.Exit(code=1)

    novelty = res.get("results", {}).get("novelty_assessment", {})
    console.print(f"[bold green]Solved Research {res['id']}[/bold green]")
    console.print(f"Selected Agents ({len(res['selected_agents'])}): {', '.join(res['selected_agents'])}")
    console.print(f"Executed Skills: {len(res['results'].get('skill_outputs', {}))}")
    console.print(f"Novelty Verdict: [cyan]{novelty.get('verdict', 'UNKNOWN')}[/cyan] — {novelty.get('confidence_note', '')}")

    if out:
        md = (
            f"# {res['title']} ({res['id']})\n\n"
            f"**Command:** {res['question']}\n\n"
            f"**Agents:** {', '.join(res['selected_agents'])}\n\n"
            f"**Novelty Verdict:** {novelty.get('verdict', 'UNKNOWN')}\n\n"
            f"## Results\n```json\n{json.dumps(res['results'], indent=2)}\n```\n"
        )
        out.write_text(md, encoding="utf-8")
        console.print(f"[green]Report saved to {out}[/green]")


@app.command()
def doctor() -> None:
    """Check AQDI Scientia environment, database, registries, tools, and providers."""
    init_db()
    settings = get_settings()
    agents = AgentRegistry().list_agents()
    skills = SkillRegistry().list_skills()
    tools = detect_scientific_tools()
    installed_tools = [t for t in tools if t.installed]
    providers = ModelRouter().detect_available_providers()

    console.print("[bold cyan]AQDI Scientia System Doctor[/bold cyan]")
    console.print(f"Python: {sys.version.split()[0]}")
    console.print(f"Execution Mode: {settings.execution_mode} (offline={settings.offline_mode})")
    console.print(f"Registered Agents: {len(agents)}")
    console.print(f"Registered Skills: {len(skills)}")
    console.print(f"Installed Scientific Tools: {len(installed_tools)} / {len(tools)}")
    console.print(f"Available Model Providers: {[k for k, v in providers.items() if v] or ['none (offline deterministic mode)']}")


@agents_app.command("list")
def agents_list(discipline: str | None = typer.Option(None, help="Filter by discipline")) -> None:
    """List registered scientific agents."""
    items = AgentRegistry().list_agents(discipline=discipline)
    table = Table(title=f"AQDI Scientia Agents ({len(items)})")
    table.add_column("#", style="cyan")
    table.add_column("Agent ID", style="green")
    table.add_column("Name")
    table.add_column("Discipline")
    for a in items:
        table.add_column if False else None
        table.add_row(str(a.number), a.agent_id, a.name, a.discipline)
    console.print(table)


@agents_app.command("info")
def agents_info(agent_id: str) -> None:
    """Show full profile of a scientific agent."""
    agent = AgentRegistry().get_agent(agent_id)
    if not agent:
        console.print(f"[red]Agent '{agent_id}' not found.[/red]")
        raise typer.Exit(code=1)
    console.print_json(agent.model_dump_json(indent=2))


@skills_app.command("list")
def skills_list(
    category: str | None = typer.Option(None, help="Filter by category folder"),
    limit: int = typer.Option(50, help="Maximum skills to display"),
) -> None:
    """List registered skills (progressive discovery metadata)."""
    items = SkillRegistry().list_skills(category=category)
    table = Table(title=f"AQDI Scientia Skills (showing {min(limit, len(items))} of {len(items)})")
    table.add_column("#", style="cyan")
    table.add_column("Skill ID", style="green")
    table.add_column("Category")
    table.add_column("Name")
    for s in items[:limit]:
        table.add_row(str(s.number), s.skill_id, s.category, s.name)
    console.print(table)


@skills_app.command("search")
def skills_search(query: str) -> None:
    """Search skills by keyword."""
    matches = SkillRegistry().search_skills(query)
    console.print(f"Found {len(matches)} matching skills for '{query}':")
    for s in matches[:25]:
        console.print(f"  - [green]{s.skill_id}[/green] ({s.category}): {s.description}")


@skills_app.command("install")
def skills_install(skill_id: str) -> None:
    """Install a skill into the local workspace database."""
    init_db()
    try:
        res = SkillRegistry().install_skill(skill_id)
        console.print(f"[green]Installed[/green] {res['skill_id']} v{res['version']}")
    except KeyError as exc:
        console.print(f"[red]{exc}[/red]")
        raise typer.Exit(code=1)


@skills_app.command("validate")
def skills_validate() -> None:
    """Validate all 500 skill directories against the Agent Skills standard."""
    reg = SkillRegistry()
    skills = reg.list_skills()
    failures: list[tuple[str, list[str]]] = []
    for s in skills:
        ok, errs = reg.validate_skill_directory(s.skill_id)
        if not ok:
            failures.append((s.skill_id, errs))
    if failures:
        console.print(f"[red]{len(failures)} skills failed validation:[/red]")
        for sid, errs in failures[:10]:
            console.print(f"  - {sid}: {errs}")
        raise typer.Exit(code=1)
    console.print(f"[green]All {len(skills)} skills passed manifest and structure validation.[/green]")


@models_app.command("detect")
def models_detect() -> None:
    """Detect available local and online AI model providers."""
    status = ModelRouter().detect_available_providers()
    for name, avail in status.items():
        badge = "[green]available[/green]" if avail else "[dim]unavailable[/dim]"
        console.print(f"  {name}: {badge}")


@models_app.command("list")
def models_list() -> None:
    """List discovered models from available providers."""
    models = ModelRouter().list_all_models()
    if not models:
        console.print("No live models discovered. Offline deterministic scientific tools remain available.")
        return
    for m in models:
        console.print(f"  - {m.provider}: [green]{m.model_id}[/green] (local={m.is_local}, license={m.license_name})")


@models_app.command("configure")
def models_configure(
    provider: str = typer.Option(..., help="Provider name (e.g. ollama, openai)"),
    model: str = typer.Option(..., help="Model identifier"),
    license_name: str = typer.Option("unknown", help="Verified model license"),
) -> None:
    """Configure the active model provider."""
    init_db()
    res = ModelRouter().configure_active_model(provider, model, license_name)
    console.print(f"[green]Configured active model:[/green] {res}")


@tools_app.command("list")
def tools_list() -> None:
    """List scientific software tools and their installation/license status."""
    tools = detect_scientific_tools()
    table = Table(title="Scientific Tool Registry")
    table.add_column("Tool ID", style="cyan")
    table.add_column("Category")
    table.add_column("Installed")
    table.add_column("Version / Path")
    table.add_column("License")
    for t in tools:
        inst = "[green]yes[/green]" if t.installed else "[dim]no[/dim]"
        table.add_row(t.tool_id, t.category, inst, t.version or "-", t.license_name)
    console.print(table)


@research_app.command("create")
def research_create(
    title: str = typer.Option(..., help="Research project title"),
    question: str = typer.Option(..., help="Scientific research question"),
    description: str = typer.Option("", help="Optional description"),
) -> None:
    """Create a new research workspace."""
    init_db()
    proj = MultiAgentOrchestrator().create_research(title=title, question=question, description=description)
    console.print(f"[green]Created research:[/green] {proj['id']}")
    console.print(f"Selected agents: {proj['selected_agents']}")


@research_app.command("run")
def research_run(research_id: str) -> None:
    """Execute a research workspace using selected agents and skills."""
    init_db()
    proj = MultiAgentOrchestrator().execute_research(research_id)
    console.print(f"[green]Research {research_id} status:[/green] {proj['status']}")
    console.print(f"Executed skills: {list(proj['results'].get('skill_outputs', {}).keys())}")


@research_app.command("status")
def research_status(research_id: str) -> None:
    """Show research workspace status and results."""
    init_db()
    proj = MultiAgentOrchestrator().get_research(research_id)
    console.print_json(json.dumps(proj, indent=2))


@research_app.command("export")
def research_export(
    research_id: str,
    fmt: str = typer.Option("markdown", "--format", help="Export format: markdown or json"),
    out: Path | None = typer.Option(None, help="Output file path"),
) -> None:
    """Export a research report with provenance."""
    init_db()
    proj = MultiAgentOrchestrator().get_research(research_id)
    if fmt == "json":
        content = json.dumps(proj, indent=2)
    else:
        content = (
            f"# {proj['title']} ({proj['id']})\n\n"
            f"**Question:** {proj['question']}\n\n"
            f"**Status:** {proj['status']}\n\n"
            f"**Agents:** {', '.join(proj['selected_agents'])}\n\n"
            f"**Skills:** {', '.join(proj['activated_skills'])}\n\n"
            f"## Provenance\n```json\n{json.dumps(proj['provenance'], indent=2)}\n```\n\n"
            f"## Results\n```json\n{json.dumps(proj['results'], indent=2)}\n```\n"
        )
    if out:
        out.write_text(content, encoding="utf-8")
        console.print(f"[green]Exported to {out}[/green]")
    else:
        console.print(content)


@benchmark_app.command("run")
def benchmark_run() -> None:
    """Run deterministic scientific skill benchmarks."""
    reg = SkillRegistry()
    sample = ["quantum-mechanics", "symbolic-mathematics", "dna-sequence-analysis", "orbital-mechanics"]
    start = time.monotonic()
    passed = 0
    for sid in sample:
        res = reg.execute_skill(sid)
        if res.get("success") and res.get("validated"):
            passed += 1
    elapsed = round(time.monotonic() - start, 3)
    console.print(f"Benchmark complete: {passed}/{len(sample)} skills passed in {elapsed}s")


@security_app.command("audit")
def security_audit() -> None:
    """Scan the repository for secrets, forbidden files, or model weights."""
    root = get_settings().project_root
    findings = scan_repository_secrets(root)
    if findings:
        console.print(f"[red]Security audit found {len(findings)} issue(s):[/red]")
        for f in findings:
            console.print(f"  - [{f['severity']}] {f['file']}: {f['issue']}")
        raise typer.Exit(code=1)
    console.print("[green]Security audit passed: 0 secrets or forbidden files detected.[/green]")


if __name__ == "__main__":
    app()
