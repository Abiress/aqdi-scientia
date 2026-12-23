"""Local vLLM server provider adapter."""

from __future__ import annotations

from core.config.settings import get_settings
from providers.openai_compatible.provider import OpenAICompatibleProvider


class VLLMProvider(OpenAICompatibleProvider):
    """Adapter for vLLM OpenAI-compatible inference server."""

    def __init__(self, base_url: str | None = None) -> None:
        super().__init__(
            name="vllm",
            base_url=base_url or get_settings().vllm_base_url,
            api_key="",
            is_local=True,
        )
