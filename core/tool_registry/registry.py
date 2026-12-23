"""Scientific Tool Registry with real environment detection and license metadata."""

from __future__ import annotations

import importlib.metadata
import importlib.util
import shutil
from typing import Literal

from pydantic import BaseModel


class ScientificToolInfo(BaseModel):
    """Metadata and live availability status of a scientific tool."""

    tool_id: str
    name: str
    category: str
    kind: Literal["python_package", "system_binary"]
    import_or_binary: str
    license_name: str
    installed: bool = False
    version: str | None = None


CATALOGUE: list[dict[str, str]] = [
    {"tool_id": "numpy", "name": "NumPy", "category": "mathematics", "kind": "python_package", "target": "numpy", "license": "BSD-3-Clause"},
    {"tool_id": "scipy", "name": "SciPy", "category": "mathematics", "kind": "python_package", "target": "scipy", "license": "BSD-3-Clause"},
    {"tool_id": "sympy", "name": "SymPy", "category": "mathematics", "kind": "python_package", "target": "sympy", "license": "BSD-3-Clause"},
    {"tool_id": "mpmath", "name": "mpmath", "category": "mathematics", "kind": "python_package", "target": "mpmath", "license": "BSD-3-Clause"},
    {"tool_id": "pandas", "name": "Pandas", "category": "data", "kind": "python_package", "target": "pandas", "license": "BSD-3-Clause"},
    {"tool_id": "polars", "name": "Polars", "category": "data", "kind": "python_package", "target": "polars", "license": "MIT"},
    {"tool_id": "duckdb", "name": "DuckDB", "category": "data", "kind": "python_package", "target": "duckdb", "license": "MIT"},
    {"tool_id": "matplotlib", "name": "Matplotlib", "category": "visualization", "kind": "python_package", "target": "matplotlib", "license": "PSF-based"},
    {"tool_id": "plotly", "name": "Plotly", "category": "visualization", "kind": "python_package", "target": "plotly", "license": "MIT"},
    {"tool_id": "statsmodels", "name": "Statsmodels", "category": "statistics", "kind": "python_package", "target": "statsmodels", "license": "BSD-3-Clause"},
    {"tool_id": "qutip", "name": "QuTiP", "category": "physics", "kind": "python_package", "target": "qutip", "license": "BSD-3-Clause"},
    {"tool_id": "astropy", "name": "Astropy", "category": "astronomy", "kind": "python_package", "target": "astropy", "license": "BSD-3-Clause"},
    {"tool_id": "qiskit", "name": "Qiskit", "category": "quantum", "kind": "python_package", "target": "qiskit", "license": "Apache-2.0"},
    {"tool_id": "cirq", "name": "Cirq", "category": "quantum", "kind": "python_package", "target": "cirq", "license": "Apache-2.0"},
    {"tool_id": "pennylane", "name": "PennyLane", "category": "quantum", "kind": "python_package", "target": "pennylane", "license": "Apache-2.0"},
    {"tool_id": "rdkit", "name": "RDKit", "category": "chemistry", "kind": "python_package", "target": "rdkit", "license": "BSD-3-Clause"},
    {"tool_id": "ase", "name": "ASE", "category": "chemistry", "kind": "python_package", "target": "ase", "license": "LGPL-2.1-or-later"},
    {"tool_id": "biopython", "name": "Biopython", "category": "biology", "kind": "python_package", "target": "Bio", "license": "Biopython/BSD"},
    {"tool_id": "scikit-bio", "name": "scikit-bio", "category": "biology", "kind": "python_package", "target": "skbio", "license": "BSD-3-Clause"},
    {"tool_id": "geopandas", "name": "GeoPandas", "category": "geospatial", "kind": "python_package", "target": "geopandas", "license": "BSD-3-Clause"},
    {"tool_id": "rasterio", "name": "Rasterio", "category": "geospatial", "kind": "python_package", "target": "rasterio", "license": "BSD-3-Clause"},
    {"tool_id": "torch", "name": "PyTorch", "category": "ai", "kind": "python_package", "target": "torch", "license": "BSD-3-Clause"},
    {"tool_id": "openfoam", "name": "OpenFOAM", "category": "engineering", "kind": "system_binary", "target": "simpleFoam", "license": "GPL-3.0"},
    {"tool_id": "calculix", "name": "CalculiX", "category": "engineering", "kind": "system_binary", "target": "ccx", "license": "GPL-2.0"},
    {"tool_id": "blast", "name": "NCBI BLAST+", "category": "biology", "kind": "system_binary", "target": "blastn", "license": "Public Domain"},
    {"tool_id": "hmmer", "name": "HMMER", "category": "biology", "kind": "system_binary", "target": "hmmsearch", "license": "BSD-3-Clause"},
]


def detect_scientific_tools() -> list[ScientificToolInfo]:
    """Detect which scientific tools are genuinely installed in the current environment."""
    results: list[ScientificToolInfo] = []
    for entry in CATALOGUE:
        installed = False
        version: str | None = None
        if entry["kind"] == "python_package":
            spec = importlib.util.find_spec(entry["target"])
            if spec is not None:
                installed = True
                try:
                    version = importlib.metadata.version(entry["tool_id"])
                except importlib.metadata.PackageNotFoundError:
                    try:
                        mod = __import__(entry["target"])
                        version = getattr(mod, "__version__", "installed")
                    except Exception:
                        version = "installed"
        else:
            path = shutil.which(entry["target"])
            if path is not None:
                installed = True
                version = path

        results.append(
            ScientificToolInfo(
                tool_id=entry["tool_id"],
                name=entry["name"],
                category=entry["category"],
                kind=entry["kind"],  # type: ignore[arg-type]
                import_or_binary=entry["target"],
                license_name=entry["license"],
                installed=installed,
                version=version,
            )
        )
    return results
