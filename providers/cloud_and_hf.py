"""Cloud, regional (Indian & Chinese), and Hugging Face model provider adapters."""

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
    """Adapter for Anthropic Claude Messages API."""

    name = "anthropic"
    is_local = False

    def __init__(self, api_key: str | None = None, base_url: str | None = None) -> None:
        settings = get_settings()
        self.api_key = api_key if api_key is not None else settings.anthropic_api_key
        self.base_url = (base_url or settings.anthropic_base_url).rstrip("/")

    def is_available(self) -> bool:
        return bool(self.api_key)

    def list_models(self) -> list[ModelInfo]:
        if not self.api_key:
            return []
        caps = ModelCapabilities(
            tool_calling=True,
            structured_output=True,
            vision=True,
            reasoning=True,
            streaming=True,
            context_window=200000,
        )
        return [
            ModelInfo(provider=self.name, model_id="claude-sonnet-4-20250514", is_local=False, license_name="proprietary-api", capabilities=caps),
            ModelInfo(provider=self.name, model_id="claude-3-7-sonnet-latest", is_local=False, license_name="proprietary-api", capabilities=caps),
            ModelInfo(provider=self.name, model_id="claude-3-5-haiku-latest", is_local=False, license_name="proprietary-api", capabilities=caps),
        ]

    def generate(self, request: GenerateRequest) -> GenerateResponse:
        if not self.api_key:
            raise RuntimeError("ANTHROPIC_API_KEY is not configured.")
        system_parts = [m["content"] for m in request.messages if m.get("role") == "system"]
        chat_messages = [m for m in request.messages if m.get("role") != "system"]
        payload: dict = {
            "model": request.model_id,
            "max_tokens": request.max_tokens,
            "temperature": request.temperature,
            "messages": chat_messages,
        }
        if system_parts:
            payload["system"] = "\n".join(system_parts)

        resp = httpx.post(
            f"{self.base_url}/v1/messages",
            headers={
                "x-api-key": self.api_key,
                "anthropic-version": "2023-06-01",
                "content-type": "application/json",
            },
            json=payload,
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
        caps = ModelCapabilities(
            tool_calling=True,
            structured_output=True,
            vision=True,
            reasoning=True,
            streaming=True,
            context_window=1048576,
        )
        return [
            ModelInfo(provider=self.name, model_id="gemini-2.5-flash", is_local=False, license_name="proprietary-api", capabilities=caps),
            ModelInfo(provider=self.name, model_id="gemini-2.5-pro", is_local=False, license_name="proprietary-api", capabilities=caps),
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


class MistralProvider(OpenAICompatibleProvider):
    """Adapter for Mistral AI API."""

    def __init__(self, api_key: str | None = None) -> None:
        settings = get_settings()
        super().__init__(
            name="mistral",
            base_url="https://api.mistral.ai/v1",
            api_key=api_key if api_key is not None else settings.mistral_api_key,
            is_local=False,
        )


class GroqProvider(OpenAICompatibleProvider):
    """Adapter for Groq fast inference API."""

    def __init__(self, api_key: str | None = None) -> None:
        settings = get_settings()
        super().__init__(
            name="groq",
            base_url="https://api.groq.com/openai/v1",
            api_key=api_key if api_key is not None else settings.groq_api_key,
            is_local=False,
        )


# --- Indian AI Model Providers ---


class SarvamProvider(OpenAICompatibleProvider):
    """Adapter for Sarvam AI (India) models."""

    def __init__(self, api_key: str | None = None, base_url: str | None = None) -> None:
        settings = get_settings()
        super().__init__(
            name="sarvam",
            base_url=base_url or settings.sarvam_base_url,
            api_key=api_key if api_key is not None else settings.sarvam_api_key,
            is_local=False,
        )

    def list_models(self) -> list[ModelInfo]:
        if not self.api_key:
            return []
        discovered = super().list_models()
        if discovered:
            return discovered
        return [
            ModelInfo(
                provider=self.name,
                model_id="sarvam-m",
                is_local=False,
                license_name="provider-terms",
                capabilities=ModelCapabilities(structured_output=True, streaming=True, context_window=32768),
            )
        ]


class KrutrimProvider(OpenAICompatibleProvider):
    """Adapter for Ola Krutrim (India) models."""

    def __init__(self, api_key: str | None = None, base_url: str | None = None) -> None:
        settings = get_settings()
        super().__init__(
            name="krutrim",
            base_url=base_url or settings.krutrim_base_url,
            api_key=api_key if api_key is not None else settings.krutrim_api_key,
            is_local=False,
        )

    def list_models(self) -> list[ModelInfo]:
        if not self.api_key:
            return []
        discovered = super().list_models()
        if discovered:
            return discovered
        return [
            ModelInfo(
                provider=self.name,
                model_id="Krutrim-spectre-v2",
                is_local=False,
                license_name="provider-terms",
                capabilities=ModelCapabilities(structured_output=True, streaming=True, context_window=32768),
            )
        ]


# --- Chinese AI Model Providers ---


class DeepSeekProvider(OpenAICompatibleProvider):
    """Adapter for DeepSeek (China) models (deepseek-chat, deepseek-reasoner)."""

    def __init__(self, api_key: str | None = None, base_url: str | None = None) -> None:
        settings = get_settings()
        super().__init__(
            name="deepseek",
            base_url=base_url or settings.deepseek_base_url,
            api_key=api_key if api_key is not None else settings.deepseek_api_key,
            is_local=False,
        )

    def list_models(self) -> list[ModelInfo]:
        if not self.api_key:
            return []
        discovered = super().list_models()
        if discovered:
            return discovered
        caps = ModelCapabilities(tool_calling=True, structured_output=True, reasoning=True, streaming=True, context_window=65536)
        return [
            ModelInfo(provider=self.name, model_id="deepseek-chat", is_local=False, license_name="provider-terms", capabilities=caps),
            ModelInfo(provider=self.name, model_id="deepseek-reasoner", is_local=False, license_name="provider-terms", capabilities=caps),
        ]


class QwenProvider(OpenAICompatibleProvider):
    """Adapter for Alibaba Qwen / DashScope (China) models."""

    def __init__(self, api_key: str | None = None, base_url: str | None = None) -> None:
        settings = get_settings()
        super().__init__(
            name="qwen",
            base_url=base_url or settings.qwen_base_url,
            api_key=api_key if api_key is not None else settings.qwen_api_key,
            is_local=False,
        )

    def list_models(self) -> list[ModelInfo]:
        if not self.api_key:
            return []
        discovered = super().list_models()
        if discovered:
            return discovered
        caps = ModelCapabilities(tool_calling=True, structured_output=True, streaming=True, context_window=131072)
        return [
            ModelInfo(provider=self.name, model_id="qwen-max", is_local=False, license_name="provider-terms", capabilities=caps),
            ModelInfo(provider=self.name, model_id="qwen-plus", is_local=False, license_name="provider-terms", capabilities=caps),
        ]


class ZhipuProvider(OpenAICompatibleProvider):
    """Adapter for Zhipu AI GLM (China) models."""

    def __init__(self, api_key: str | None = None, base_url: str | None = None) -> None:
        settings = get_settings()
        super().__init__(
            name="zhipu",
            base_url=base_url or settings.zhipu_base_url,
            api_key=api_key if api_key is not None else settings.zhipu_api_key,
            is_local=False,
        )


class MoonshotProvider(OpenAICompatibleProvider):
    """Adapter for Moonshot AI Kimi (China) models."""

    def __init__(self, api_key: str | None = None, base_url: str | None = None) -> None:
        settings = get_settings()
        super().__init__(
            name="moonshot",
            base_url=base_url or settings.moonshot_base_url,
            api_key=api_key if api_key is not None else settings.moonshot_api_key,
            is_local=False,
        )


class YiProvider(OpenAICompatibleProvider):
    """Adapter for 01.AI Yi (China) models."""

    def __init__(self, api_key: str | None = None, base_url: str | None = None) -> None:
        settings = get_settings()
        super().__init__(
            name="yi",
            base_url=base_url or settings.yi_base_url,
            api_key=api_key if api_key is not None else settings.yi_api_key,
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
