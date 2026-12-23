"""Provider-independent Model Router with local-first and offline support."""

from __future__ import annotations

from core.config.settings import get_settings
from core.database.models import ModelConfigRecord, get_session
from providers.base.adapter import BaseModelProvider, GenerateRequest, GenerateResponse, ModelInfo
from providers.cloud_and_hf import (
    AnthropicProvider,
    GeminiProvider,
    HuggingFaceProvider,
    OpenRouterProvider,
)
from providers.llama_cpp.provider import LlamaCppProvider
from providers.ollama.provider import OllamaProvider
from providers.openai_compatible.provider import OpenAICompatibleProvider
from providers.vllm.provider import VLLMProvider


class ModelRouter:
    """Routes inference requests across local and optional online providers."""

    def __init__(self) -> None:
        self.providers: dict[str, BaseModelProvider] = {
            "ollama": OllamaProvider(),
            "llama_cpp": LlamaCppProvider(),
            "vllm": VLLMProvider(),
            "huggingface": HuggingFaceProvider(),
            "openai": OpenAICompatibleProvider(),
            "anthropic": AnthropicProvider(),
            "google": GeminiProvider(),
            "openrouter": OpenRouterProvider(),
        }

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
        database_url: str | None = None,
    ) -> dict[str, str | bool]:
        """Persist active model configuration in the local database."""
        if provider not in self.providers:
            raise ValueError(f"Unknown provider: {provider}")
        prov = self.providers[provider]
        with get_session(database_url) as session:
            session.query(ModelConfigRecord).update({ModelConfigRecord.is_active: False})
            record = ModelConfigRecord(
                provider=provider,
                model_name=model_name,
                is_local=prov.is_local,
                is_active=True,
                license_name=license_name,
            )
            session.add(record)
            session.commit()
        return {
            "provider": provider,
            "model_name": model_name,
            "is_local": prov.is_local,
            "license_name": license_name,
        }

    def get_active_model(self, database_url: str | None = None) -> dict[str, str | bool] | None:
        """Retrieve currently active model configuration."""
        with get_session(database_url) as session:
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
            }

    def generate(
        self,
        request: GenerateRequest,
        preferred_provider: str | None = None,
    ) -> GenerateResponse:
        """Route a generation request respecting offline mode and fallback order."""
        settings = get_settings()
        order: list[str] = []
        if preferred_provider and preferred_provider in self.providers:
            order.append(preferred_provider)

        if settings.execution_mode == "online_preferred" and not settings.offline_mode:
            order.extend(["openai", "anthropic", "google", "openrouter", "ollama", "llama_cpp", "vllm"])
        else:
            order.extend(["ollama", "llama_cpp", "vllm", "openai", "anthropic", "google", "openrouter"])

        seen: set[str] = set()
        last_error: Exception | None = None
        for name in order:
            if name in seen:
                continue
            seen.add(name)
            prov = self.providers[name]
            if settings.offline_mode and not prov.is_local:
                continue
            if not prov.is_available():
                continue
            try:
                return prov.generate(request)
            except Exception as exc:
                last_error = exc
                continue

        raise RuntimeError(
            f"No available model provider could fulfill request (offline_mode={settings.offline_mode}). "
            f"Last error: {last_error}"
        )
