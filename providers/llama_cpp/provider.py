"""Local llama.cpp server provider adapter."""

from __future__ import annotations

from core.config.settings import get_settings
from providers.openai_compatible.provider import OpenAICompatibleProvider


class LlamaCppProvider(OpenAICompatibleProvider):
    """Adapter for llama.cpp HTTP server."""

    def __init__(self, base_url: str | None = None) -> None:
        super().__init__(
            name="llama_cpp",
            base_url=base_url or get_settings().llama_cpp_base_url,
            api_key="",
            is_local=True,
        )
