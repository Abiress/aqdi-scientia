"""Anthropic, Google Gemini, OpenRouter, and Hugging Face provider adapters."""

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
from providers.openai_compatible.provider import OpenAICompatibleProvider


class AnthropicProvider(BaseModelProvider):
    """Adapter for Anthropic Messages API."""

    name = "anthropic"
    is_local = False

    def __init__(self, api_key: str | None = None) -> None:
        self.api_key = api_key if api_key is not None else get_settings().anthropic_api_key

    def is_available(self) -> bool:
        return bool(self.api_key)

    def list_models(self) -> list[ModelInfo]:
        if not self.api_key:
            return []
        return [
            ModelInfo(
                provider=self.name,
                model_id="claude-3-5-sonnet-latest",
                is_local=False,
                license_name="proprietary-api",
                capabilities=ModelCapabilities(
                    tool_calling=True,
                    structured_output=True,
                    vision=True,
                    reasoning=True,
                    streaming=True,
                    context_window=200000,
                ),
            )
        ]

    def generate(self, request: GenerateRequest) -> GenerateResponse:
        if not self.api_key:
            raise RuntimeError("ANTHROPIC_API_KEY is not configured.")
        resp = httpx.post(
            "https://api.anthropic.com/v1/messages",
            headers={
                "x-api-key": self.api_key,
                "anthropic-version": "2023-06-01",
                "content-type": "application/json",
            },
            json={
                "model": request.model_id,
                "max_tokens": request.max_tokens,
                "messages": request.messages,
            },
            timeout=request.timeout_seconds,
        )
        resp.raise_for_status()
        data = resp.json()
        text_blocks = [b.get("text", "") for b in data.get("content", []) if b.get("type") == "text"]
        return GenerateResponse(
            provider=self.name,
            model_id=request.model_id,
            content="\n".join(text_blocks),
            usage=data.get("usage", {}),
            raw=data,
        )


class GeminiProvider(BaseModelProvider):
    """Adapter for Google Gemini REST API."""

    name = "google"
    is_local = False

    def __init__(self, api_key: str | None = None) -> None:
        self.api_key = api_key if api_key is not None else get_settings().gemini_api_key

    def is_available(self) -> bool:
        return bool(self.api_key)

    def list_models(self) -> list[ModelInfo]:
        if not self.api_key:
            return []
        return [
            ModelInfo(
                provider=self.name,
                model_id="gemini-2.5-flash",
                is_local=False,
                license_name="proprietary-api",
                capabilities=ModelCapabilities(
                    tool_calling=True,
                    structured_output=True,
                    vision=True,
                    reasoning=True,
                    streaming=True,
                    context_window=1048576,
                ),
            )
        ]

    def generate(self, request: GenerateRequest) -> GenerateResponse:
        if not self.api_key:
            raise RuntimeError("GEMINI_API_KEY is not configured.")
        contents = [
            {"role": "user" if m["role"] == "user" else "model", "parts": [{"text": m["content"]}]}
            for m in request.messages
        ]
        url = (
            f"https://generativelanguage.googleapis.com/v1beta/models/"
            f"{request.model_id}:generateContent?key={self.api_key}"
        )
        resp = httpx.post(url, json={"contents": contents}, timeout=request.timeout_seconds)
        resp.raise_for_status()
        data = resp.json()
        content = (
            data.get("candidates", [{}])[0]
            .get("content", {})
            .get("parts", [{}])[0]
            .get("text", "")
        )
        return GenerateResponse(
            provider=self.name,
            model_id=request.model_id,
            content=content,
            raw=data,
        )


class OpenRouterProvider(OpenAICompatibleProvider):
    """Adapter for OpenRouter multi-provider API."""

    def __init__(self, api_key: str | None = None) -> None:
        settings = get_settings()
        super().__init__(
            name="openrouter",
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key if api_key is not None else settings.openrouter_api_key,
            is_local=False,
        )


class HuggingFaceProvider(BaseModelProvider):
    """Adapter for Hugging Face model discovery (never auto-downloads weights)."""

    name = "huggingface"
    is_local = True

    def is_available(self) -> bool:
        try:
            import importlib.util

            return importlib.util.find_spec("transformers") is not None
        except Exception:
            return False

    def list_models(self) -> list[ModelInfo]:
        return []

    def generate(self, request: GenerateRequest) -> GenerateResponse:
        raise RuntimeError(
            "Direct Hugging Face Transformers inference requires explicit local model weight "
            "download and license verification by the user."
        )
