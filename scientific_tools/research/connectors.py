"""Optional scientific literature and repository connectors (Crossref, OpenAlex, arXiv, PubMed, Europe PMC, Zenodo)."""

from __future__ import annotations

from typing import Any

import httpx
from pydantic import BaseModel, Field

from core.config.settings import get_settings


class LiteratureRecord(BaseModel):
    """Standardized literature metadata record with provenance."""

    source: str
    title: str
    authors: list[str] = Field(default_factory=list)
    doi: str | None = None
    url: str | None = None
    published_year: int | None = None
    access_status: str = "unknown"
    license_url: str | None = None


def _ensure_online() -> None:
    if get_settings().offline_mode:
        raise RuntimeError("Literature network queries are disabled in offline_mode.")


def search_openalex(query: str, limit: int = 5) -> list[LiteratureRecord]:
    """Search OpenAlex works API."""
    _ensure_online()
    resp = httpx.get(
        "https://api.openalex.org/works",
        params={"search": query, "per-page": limit},
        timeout=10.0,
    )
    resp.raise_for_status()
    data = resp.json()
    records: list[LiteratureRecord] = []
    for work in data.get("results", []):
        authors = [
            a.get("author", {}).get("display_name", "")
            for a in work.get("authorships", [])
            if a.get("author", {}).get("display_name")
        ]
        oa = work.get("open_access", {})
        records.append(
            LiteratureRecord(
                source="openalex",
                title=work.get("title") or "Untitled",
                authors=authors,
                doi=(work.get("doi") or "").replace("https://doi.org/", "") or None,
                url=work.get("id"),
                published_year=work.get("publication_year"),
                access_status="open_access" if oa.get("is_oa") else "closed_or_unknown",
            )
        )
    return records


def resolve_doi_crossref(doi: str) -> LiteratureRecord:
    """Resolve a DOI via Crossref REST API."""
    _ensure_online()
    resp = httpx.get(f"https://api.crossref.org/works/{doi}", timeout=10.0)
    resp.raise_for_status()
    msg: dict[str, Any] = resp.json().get("message", {})
    titles = msg.get("title") or ["Untitled"]
    authors = [
        f"{a.get('given', '')} {a.get('family', '')}".strip()
        for a in msg.get("author", [])
    ]
    issued = msg.get("issued", {}).get("date-parts", [[None]])
    year = issued[0][0] if issued and issued[0] else None
    licenses = msg.get("license") or []
    return LiteratureRecord(
        source="crossref",
        title=titles[0],
        authors=authors,
        doi=msg.get("DOI", doi),
        url=msg.get("URL"),
        published_year=year,
        license_url=licenses[0].get("URL") if licenses else None,
    )


def search_europepmc(query: str, limit: int = 5) -> list[LiteratureRecord]:
    """Search Europe PMC REST API."""
    _ensure_online()
    resp = httpx.get(
        "https://www.ebi.ac.uk/europepmc/webservices/rest/search",
        params={"query": query, "format": "json", "pageSize": limit},
        timeout=10.0,
    )
    resp.raise_for_status()
    results = resp.json().get("resultList", {}).get("result", [])
    records: list[LiteratureRecord] = []
    for item in results:
        records.append(
            LiteratureRecord(
                source="europepmc",
                title=item.get("title", "Untitled"),
                authors=[a.strip() for a in (item.get("authorString") or "").split(",") if a.strip()],
                doi=item.get("doi"),
                published_year=int(item["pubYear"]) if str(item.get("pubYear", "")).isdigit() else None,
                access_status="open_access" if item.get("isOpenAccess") == "Y" else "unknown",
            )
        )
    return records
