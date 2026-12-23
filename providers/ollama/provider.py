"""Local Ollama model provider adapter."""

from __future__ import annotations

import httpx

from core.config.settings import get_settings
from providers.base.adapter import (
    BaseModelProvider,
    GenerateRequest,
    GenerateResponse,
    ModelCapabilities,
    ModelInfo,
)


class OllamaProvider(BaseModelProvider):
    """Adapter for local Ollama inference server."""

    name = "ollama"
    is_local = True

    def __init__(self, base_url: str | None = None) -> None:
        self.base_url = (base_url or get_settings().ollama_base_url).rstrip("/")

    def is_available(self) -> bool:
        try:
            resp = httpx.get(f"{self.base_url}/api/tags", timeout=2.0)
            return resp.status_code == 200
        except httpx.HTTPError:
            return False

    def list_models(self) -> list[ModelInfo]:
        try:
            resp = httpx.get(f"{self.base_url}/api/tags", timeout=3.0)
            resp.raise_for_status()
            data = resp.json()
            models: list[ModelInfo] = []
            for item in data.get("models", []):
                name = item.get("name", "")
                if name:
                    models.append(
                        ModelInfo(
                            provider=self.name,
                            model_id=name,
                            is_local=True,
                            is_open_weight=True,
                            license_name="model-specific (check Ollama library)",
                            capabilities=ModelCapabilities(
                                tool_calling=True,
                                structured_output=True,
                                streaming=True,
                                context_window=8192,
                            ),
                        )
                    )
            return models
        except httpx.HTTPError:
            return []

    def generate(self, request: GenerateRequest) -> GenerateResponse:
        payload = {
            "model": request.model_id,
            "messages": request.messages,
            "stream": False,
            "options": {"temperature": request.temperature},
        }
        if request.require_json:
            payload["format"] = "json"
        resp = httpx.post(
            f"{self.base_url}/api/chat",
            json=payload,
            timeout=request.timeout_seconds,
        )
        resp.raise_for_status()
        data = resp.json()
        content = data.get("message", {}).get("content", "")
        return GenerateResponse(
            provider=self.name,
            model_id=request.model_id,
            content=content,
            usage={
                "prompt_tokens": int(data.get("prompt_eval_count", 0)),
                "completion_tokens": int(data.get("eval_count", 0)),
            },
            raw=data,
        )
