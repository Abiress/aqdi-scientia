"""Isolated subprocess execution sandbox for scientific scripts."""

from __future__ import annotations

import json
import os
import resource
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

from pydantic import BaseModel, Field

from core.config.settings import get_settings


class SandboxResult(BaseModel):
    """Structured result from sandboxed script execution."""

    success: bool
    exit_code: int
    stdout: str = ""
    stderr: str = ""
    output: dict[str, Any] = Field(default_factory=dict)
    duration_seconds: float = 0.0
    timed_out: bool = False


def _limit_resources(memory_mb: int, cpu_seconds: int) -> None:
    """Apply OS-level resource limits inside child process."""
    # OpenBLAS/NumPy reserve large virtual address space; enforce RLIMIT_DATA for heap
    # and keep RLIMIT_AS generous enough for shared libraries while still bounded.
    data_bytes = memory_mb * 1024 * 1024
    as_bytes = max(memory_mb, 2048) * 1024 * 1024
    try:
        resource.setrlimit(resource.RLIMIT_CPU, (cpu_seconds, cpu_seconds))
    except (ValueError, OSError):
        pass
    try:
        resource.setrlimit(resource.RLIMIT_DATA, (data_bytes, data_bytes))
    except (ValueError, OSError):
        pass
    try:
        resource.setrlimit(resource.RLIMIT_AS, (as_bytes, as_bytes))
    except (ValueError, OSError):
        pass


def run_python_script_sandboxed(
    script_path: Path,
    payload: dict[str, Any],
    timeout_seconds: int | None = None,
    memory_mb: int | None = None,
    working_dir: Path | None = None,
) -> SandboxResult:
    """Execute a Python script in an isolated subprocess with JSON stdin/stdout."""
    settings = get_settings()
    timeout = timeout_seconds or settings.sandbox_timeout_seconds
    mem_limit = memory_mb or settings.sandbox_memory_mb

    if not script_path.exists():
        return SandboxResult(
            success=False,
            exit_code=-1,
            stderr=f"Script not found: {script_path}",
        )

    env = {
        "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
        "PYTHONNOUSERSITE": "1",
        "PYTHONDONTWRITEBYTECODE": "1",
        "PYTHONPATH": str(settings.project_root),
        "OPENBLAS_NUM_THREADS": "1",
        "OMP_NUM_THREADS": "1",
        "MKL_NUM_THREADS": "1",
    }

    start = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="scientia_sandbox_") as tmpdir:
        cwd = str(working_dir or tmpdir)
        try:
            proc = subprocess.run(
                [sys.executable, str(script_path)],
                input=json.dumps(payload),
                text=True,
                capture_output=True,
                timeout=timeout,
                cwd=cwd,
                env=env,
                preexec_fn=lambda: _limit_resources(mem_limit, timeout),
            )
            duration = round(time.monotonic() - start, 4)
            parsed_output: dict[str, Any] = {}
            if proc.stdout.strip():
                try:
                    parsed_output = json.loads(proc.stdout.strip().splitlines()[-1])
                except json.JSONDecodeError:
                    parsed_output = {"raw_stdout": proc.stdout.strip()}

            return SandboxResult(
                success=proc.returncode == 0,
                exit_code=proc.returncode,
                stdout=proc.stdout,
                stderr=proc.stderr,
                output=parsed_output,
                duration_seconds=duration,
                timed_out=False,
            )
        except subprocess.TimeoutExpired as exc:
            duration = round(time.monotonic() - start, 4)
            return SandboxResult(
                success=False,
                exit_code=-1,
                stdout=exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or ""),
                stderr=f"Sandbox execution timed out after {timeout}s",
                duration_seconds=duration,
                timed_out=True,
            )
