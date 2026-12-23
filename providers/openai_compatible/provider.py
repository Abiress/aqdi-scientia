"""OpenAI and OpenAI-compatible provider adapter (also used by llama.cpp and vLLM)."""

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


class OpenAICompatibleProvider(BaseModelProvider):
    """Adapter for OpenAI or any OpenAI-compatible REST endpoint."""

    def __init__(
        self,
        name: str = "openai",
        base_url: str | None = None,
        api_key: str | None = None,
        is_local: bool = False,
    ) -> None:
        settings = get_settings()
        self.name = name
        self.is_local = is_local
        self.base_url = (base_url or settings.openai_base_url).rstrip("/")
        self.api_key = api_key if api_key is not None else settings.openai_api_key

    def is_available(self) -> bool:
        if not self.is_local and not self.api_key:
            return False
        try:
            headers = {"Authorization": f"Bearer {self.api_key}"} if self.api_key else {}
            resp = httpx.get(f"{self.base_url}/models", headers=headers, timeout=2.5)
            return resp.status_code == 200
        except httpx.HTTPError:
            return False

    def list_models(self) -> list[ModelInfo]:
        if not self.is_local and not self.api_key:
            return []
        try:
            headers = {"Authorization": f"Bearer {self.api_key}"} if self.api_key else {}
            resp = httpx.get(f"{self.base_url}/models", headers=headers, timeout=4.0)
            resp.raise_for_status()
            data = resp.json()
            return [
                ModelInfo(
                    provider=self.name,
                    model_id=m["id"],
                    is_local=self.is_local,
                    is_open_weight=self.is_local,
                    license_name="local-open-weight" if self.is_local else "proprietary-api",
                    capabilities=ModelCapabilities(
                        tool_calling=True,
                        structured_output=True,
                        streaming=True,
                        context_window=32768,
                    ),
                )
                for m in data.get("data", [])
                if "id" in m
            ]
        except httpx.HTTPError:
            return []

    def generate(self, request: GenerateRequest) -> GenerateResponse:
        if not self.is_local and not self.api_key:
            raise RuntimeError(f"Provider '{self.name}' requires an API key in environment.")
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        payload: dict = {
            "model": request.model_id,
            "messages": request.messages,
            "temperature": request.temperature,
            "max_tokens": request.max_tokens,
        }
        if request.require_json:
            payload["response_format"] = {"type": "json_object"}
        resp = httpx.post(
            f"{self.base_url}/chat/completions",
            headers=headers,
            json=payload,
            timeout=request.timeout_seconds,
        )
        resp.raise_for_status()
        data = resp.json()
        content = data["choices"][0]["message"]["content"]
        return GenerateResponse(
            provider=self.name,
            model_id=request.model_id,
            content=content,
            usage=data.get("usage", {}),
            raw=data,
        )
