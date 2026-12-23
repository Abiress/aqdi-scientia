"""Provider-independent Model Router with local-first, capability negotiation, and offline support."""

from __future__ import annotations

import time
from typing import Any

from core.audit.logger import record_audit_event
from core.config.settings import get_settings
from core.database.models import ModelConfigRecord, get_session
from providers.base.adapter import (
    BaseModelProvider,
    GenerateRequest,
    GenerateResponse,
    ModelCapabilities,
    ModelInfo,
)
from providers.cloud_and_hf import (
    AnthropicProvider,
    DeepSeekProvider,
    GeminiProvider,
    GroqProvider,
    HuggingFaceProvider,
    KrutrimProvider,
    MistralProvider,
    MoonshotProvider,
    OpenRouterProvider,
    QwenProvider,
    SarvamProvider,
    YiProvider,
    ZhipuProvider,
)
from providers.llama_cpp.provider import LlamaCppProvider
from providers.ollama.provider import OllamaProvider
from providers.openai_compatible.provider import OpenAICompatibleProvider
from providers.vllm.provider import VLLMProvider

PROVIDER_GROUPS: dict[str, str] = {
    "ollama": "local",
    "llama_cpp": "local",
    "vllm": "local",
    "huggingface": "local",
    "openai": "global",
    "anthropic": "global",
    "google": "global",
    "openrouter": "global",
    "mistral": "global",
    "groq": "global",
    "sarvam": "indian",
    "krutrim": "indian",
    "deepseek": "chinese",
    "qwen": "chinese",
    "zhipu": "chinese",
    "moonshot": "chinese",
    "yi": "chinese",
}


class ModelRouter:
    """Routes inference requests across local, Indian, Chinese, and global providers."""

    def __init__(self, database_url: str | None = None) -> None:
        self.database_url = database_url
        self.providers: dict[str, BaseModelProvider] = {
            "ollama": OllamaProvider(),
            "llama_cpp": LlamaCppProvider(),
            "vllm": VLLMProvider(),
            "huggingface": HuggingFaceProvider(),
            "openai": OpenAICompatibleProvider(),
            "anthropic": AnthropicProvider(),
            "google": GeminiProvider(),
            "openrouter": OpenRouterProvider(),
            "mistral": MistralProvider(),
            "groq": GroqProvider(),
            "sarvam": SarvamProvider(),
            "krutrim": KrutrimProvider(),
            "deepseek": DeepSeekProvider(),
            "qwen": QwenProvider(),
            "zhipu": ZhipuProvider(),
            "moonshot": MoonshotProvider(),
            "yi": YiProvider(),
        }

    def list_provider_metadata(self) -> list[dict[str, Any]]:
        """Return all supported providers with region/group and live availability."""
        avail = self.detect_available_providers()
        return [
            {
                "provider": name,
                "group": PROVIDER_GROUPS.get(name, "other"),
                "is_local": prov.is_local,
                "available": avail.get(name, False),
            }
            for name, prov in self.providers.items()
        ]

    def detect_available_providers(self) -> dict[str, bool]:
        """Probe which providers are currently reachable/configured."""
        settings = get_settings()
        status: dict[str, bool] = {}
        for name, prov in self.providers.items():
            if settings.offline_mode and not prov.is_local:
                status[name] = False
            else:
                status[name] = prov.is_available()
        return status

    def list_all_models(self) -> list[ModelInfo]:
        """Discover models from all currently available providers."""
        settings = get_settings()
        models: list[ModelInfo] = []
        for prov in self.providers.values():
            if settings.offline_mode and not prov.is_local:
                continue
            if prov.is_available():
                models.extend(prov.list_models())
        return models

    def configure_active_model(
        self,
        provider: str,
        model_name: str,
        license_name: str = "unknown",
        capabilities: ModelCapabilities | None = None,
        database_url: str | None = None,
    ) -> dict[str, Any]:
        """Persist active model configuration in the local database."""
        if provider not in self.providers:
            raise ValueError(f"Unknown provider: {provider}")
        prov = self.providers[provider]
        caps = (capabilities or ModelCapabilities(structured_output=True, tool_calling=True)).model_dump()
        db_url = database_url or self.database_url
        with get_session(db_url) as session:
            session.query(ModelConfigRecord).update({ModelConfigRecord.is_active: False})
            record = ModelConfigRecord(
                provider=provider,
                model_name=model_name,
                is_local=prov.is_local,
                is_active=True,
                capabilities=caps,
                license_name=license_name,
            )
            session.add(record)
            session.commit()
        return {
            "provider": provider,
            "model_name": model_name,
            "is_local": prov.is_local,
            "license_name": license_name,
            "capabilities": caps,
        }

    def get_active_model(self, database_url: str | None = None) -> dict[str, Any] | None:
        """Retrieve currently active model configuration."""
        db_url = database_url or self.database_url
        with get_session(db_url) as session:
            rec = (
                session.query(ModelConfigRecord)
                .filter(ModelConfigRecord.is_active.is_(True))
                .order_by(ModelConfigRecord.id.desc())
                .first()
            )
            if not rec:
                return None
            return {
                "provider": rec.provider,
                "model_name": rec.model_name,
                "is_local": rec.is_local,
                "license_name": rec.license_name,
                "capabilities": rec.capabilities or {},
            }

    def negotiate_provider(
        self,
        request: GenerateRequest,
        preferred_provider: str | None = None,
    ) -> tuple[BaseModelProvider, ModelInfo]:
        """Select a provider and verify capability compatibility before execution."""
        settings = get_settings()
        active = self.get_active_model()
        order: list[str] = []
        if preferred_provider and preferred_provider in self.providers:
            order.append(preferred_provider)
        elif active and active.get("provider") in self.providers:
            order.append(str(active["provider"]))

        online_order = [
            "openai", "anthropic", "google", "deepseek", "qwen", "sarvam",
            "krutrim", "zhipu", "moonshot", "yi", "mistral", "groq", "openrouter",
        ]
        local_order = ["ollama", "llama_cpp", "vllm"]
        if settings.execution_mode == "online_preferred" and not settings.offline_mode:
            order.extend(online_order + local_order)
        else:
            order.extend(local_order + online_order)

        seen: set[str] = set()
        rejection_reasons: list[str] = []
        for name in order:
            if name in seen:
                continue
            seen.add(name)
            prov = self.providers[name]
            if settings.offline_mode and not prov.is_local:
                rejection_reasons.append(f"{name}: blocked by offline_mode")
                continue
            if not prov.is_available():
                rejection_reasons.append(f"{name}: unavailable")
                continue

            models = prov.list_models()
            candidate = next(
                (m for m in models if m.model_id == request.model_id),
                models[0] if models else ModelInfo(
                    provider=name,
                    model_id=request.model_id,
                    is_local=prov.is_local,
                    capabilities=ModelCapabilities(structured_output=True, tool_calling=True),
                ),
            )
            ok, reason = prov.supports_requirements(candidate, request)
            if ok:
                return prov, candidate
            rejection_reasons.append(f"{name}: {reason}")

        raise RuntimeError(
            f"No compatible model provider found (offline_mode={settings.offline_mode}). "
            f"Details: {'; '.join(rejection_reasons)}"
        )

    def generate(
        self,
        request: GenerateRequest,
        preferred_provider: str | None = None,
    ) -> GenerateResponse:
        """Route a generation request with capability negotiation, fallback, and audit logging."""
        prov, model_info = self.negotiate_provider(request, preferred_provider=preferred_provider)
        effective_req = request.model_copy(update={"model_id": model_info.model_id})
        start = time.monotonic()
        resp = prov.generate(effective_req)
        duration = round(time.monotonic() - start, 3)

        record_audit_event(
            event_type="model_inference",
            actor="model_router",
            action=f"{prov.name}:{model_info.model_id}",
            status="success",
            details={"duration_seconds": duration, "usage": resp.usage},
            database_url=self.database_url,
        )
        return resp
