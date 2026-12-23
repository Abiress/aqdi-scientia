"""Provenance and reproducibility tracking for scientific executions."""

from __future__ import annotations

import hashlib
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from pydantic import BaseModel, Field


class ProvenanceRecord(BaseModel):
    """Captures full reproducibility metadata for an execution."""

    execution_id: str
    timestamp_utc: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    python_version: str = Field(default_factory=lambda: sys.version.split()[0])
    platform: str = Field(default_factory=platform.platform)
    agent_id: str = ""
    skill_id: str = ""
    model_provider: str = "deterministic"
    model_name: str = "none"
    random_seed: int | None = None
    parameters: dict[str, Any] = Field(default_factory=dict)
    input_sha256: str = ""
    output_sha256: str = ""
    software_versions: dict[str, str] = Field(default_factory=dict)
    sources: list[str] = Field(default_factory=list)


def hash_bytes(data: bytes) -> str:
    """Return SHA-256 hex digest."""
    return hashlib.sha256(data).hexdigest()


def hash_file(path: Path) -> str:
    """Compute SHA-256 of a file without modifying it."""
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def collect_software_versions() -> dict[str, str]:
    """Collect versions of installed scientific packages."""
    versions: dict[str, str] = {"python": sys.version.split()[0]}
    for pkg in ("numpy", "scipy", "sympy", "mpmath", "pandas", "matplotlib", "fastapi", "pydantic"):
        try:
            mod = __import__(pkg)
            versions[pkg] = getattr(mod, "__version__", "unknown")
        except ImportError:
            pass
    return versions
