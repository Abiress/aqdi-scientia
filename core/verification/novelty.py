"""Discovery, Prior-Art Similarity, and Epistemic Novelty Assessment Engine."""

from __future__ import annotations

import re
from enum import StrEnum

from pydantic import BaseModel, Field

from core.config.settings import get_settings
from scientific_tools.research.connectors import LiteratureRecord, search_europepmc, search_openalex


class NoveltyVerdict(StrEnum):
    """Honest epistemic classification of a scientific finding."""

    SIMILAR_TO_EXISTING = "SIMILAR_TO_EXISTING"
    POTENTIALLY_NOVEL = "POTENTIALLY_NOVEL"
    UNKNOWN_INSUFFICIENT_EVIDENCE = "UNKNOWN_INSUFFICIENT_EVIDENCE"


class MatchedWork(BaseModel):
    """A prior-art publication compared against the discovery."""

    title: str
    source: str
    doi: str | None = None
    url: str | None = None
    published_year: int | None = None
    similarity_score: float


class NoveltyAssessment(BaseModel):
    """Structured result of checking whether a finding is similar, potentially novel, or unknown."""

    verdict: NoveltyVerdict
    confidence_note: str
    max_similarity: float = 0.0
    checked_sources_count: int = 0
    closest_works: list[MatchedWork] = Field(default_factory=list)
    computational_support: bool = False
    limitations: list[str] = Field(default_factory=list)


_STOPWORDS = frozenset({
    "the", "and", "for", "with", "that", "this", "from", "into", "using",
    "could", "would", "have", "what", "when", "where", "which", "about",
    "study", "analysis", "research", "investigate", "whether", "proposed",
})


def _tokenize(text: str) -> set[str]:
    return {
        tok for tok in re.findall(r"[a-z0-9]{3,}", text.lower())
        if tok not in _STOPWORDS
    }


def compute_text_similarity(query: str, candidate_title: str) -> float:
    """Compute Jaccard token similarity between a research query and a publication title."""
    q_toks = _tokenize(query)
    c_toks = _tokenize(candidate_title)
    if not q_toks or not c_toks:
        return 0.0
    return round(len(q_toks & c_toks) / len(q_toks | c_toks), 4)


def assess_discovery_novelty(
    question: str,
    computational_support: bool = False,
    local_reference_titles: list[str] | None = None,
    similarity_threshold: float = 0.35,
) -> NoveltyAssessment:
    """Determine if a finding is SIMILAR_TO_EXISTING, POTENTIALLY_NOVEL, or UNKNOWN_INSUFFICIENT_EVIDENCE."""
    settings = get_settings()
    candidates: list[LiteratureRecord] = []
    network_errors: list[str] = []

    if local_reference_titles:
        for t in local_reference_titles:
            candidates.append(LiteratureRecord(source="local_reference", title=t))

    if not settings.offline_mode:
        for connector in (search_openalex, search_europepmc):
            try:
                candidates.extend(connector(question, limit=5))
            except Exception as exc:
                network_errors.append(str(exc))

    if not candidates:
        reason = (
            "Offline mode is enabled and no local reference corpus was provided."
            if settings.offline_mode
            else f"No literature records retrieved ({'; '.join(network_errors) or 'empty result'})."
        )
        return NoveltyAssessment(
            verdict=NoveltyVerdict.UNKNOWN_INSUFFICIENT_EVIDENCE,
            confidence_note=f"I do not know if this is novel: {reason}",
            computational_support=computational_support,
            limitations=[
                "Prior-art literature could not be checked.",
                "Cannot claim novelty without comparing against published works.",
            ],
        )

    scored: list[MatchedWork] = []
    for rec in candidates:
        sim = compute_text_similarity(question, rec.title)
        scored.append(
            MatchedWork(
                title=rec.title,
                source=rec.source,
                doi=rec.doi,
                url=rec.url,
                published_year=rec.published_year,
                similarity_score=sim,
            )
        )
    scored.sort(key=lambda w: w.similarity_score, reverse=True)
    top = scored[:5]
    max_sim = top[0].similarity_score if top else 0.0

    if max_sim >= similarity_threshold:
        return NoveltyAssessment(
            verdict=NoveltyVerdict.SIMILAR_TO_EXISTING,
            confidence_note=(
                f"Similar to existing work (max token similarity={max_sim:.2f} >= {similarity_threshold}). "
                "Review matched publications before claiming novelty."
            ),
            max_similarity=max_sim,
            checked_sources_count=len(candidates),
            closest_works=top,
            computational_support=computational_support,
            limitations=["Title-level similarity check only; full-text comparison requires reading the matched papers."],
        )

    if not computational_support:
        return NoveltyAssessment(
            verdict=NoveltyVerdict.UNKNOWN_INSUFFICIENT_EVIDENCE,
            confidence_note=(
                f"Low similarity to {len(candidates)} checked works (max={max_sim:.2f}), "
                "but no validated computational or experimental evidence was produced yet."
            ),
            max_similarity=max_sim,
            checked_sources_count=len(candidates),
            closest_works=top,
            computational_support=False,
            limitations=["Run deterministic calculations or provide experimental measurements before proposing novelty."],
        )

    return NoveltyAssessment(
        verdict=NoveltyVerdict.POTENTIALLY_NOVEL,
        confidence_note=(
            f"Potentially novel: low overlap (max={max_sim:.2f}) across {len(candidates)} checked works "
            "and supported by validated computational results. Provisional pending peer review."
        ),
        max_similarity=max_sim,
        checked_sources_count=len(candidates),
        closest_works=top,
        computational_support=True,
        limitations=[
            "Checked against a bounded sample of literature; exhaustive patent/full-text review is still required.",
            "Classified as a proposed hypothesis supported by reproducible computation, not an established finding.",
        ],
    )
