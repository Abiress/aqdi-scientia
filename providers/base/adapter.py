"""Base model provider interface and capability negotiation models."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from pydantic import BaseModel, Field


class ModelCapabilities(BaseModel):
    """Capabilities supported by a specific model."""

    tool_calling: bool = False
    structured_output: bool = False
    vision: bool = False
    reasoning: bool = False
    streaming: bool = False
    context_window: int = 8192


class ModelInfo(BaseModel):
    """Metadata for a discovered or configured model."""

    provider: str
    model_id: str
    is_local: bool
    is_open_weight: bool = False
    license_name: str = "unknown"
    commercial_allowed: bool | None = None
    capabilities: ModelCapabilities = Field(default_factory=ModelCapabilities)


class GenerateRequest(BaseModel):
    """Provider-independent generation request."""

    model_id: str
    messages: list[dict[str, str]]
    temperature: float = 0.2
    max_tokens: int = 1024
    require_json: bool = False
    require_tools: bool = False
    timeout_seconds: float = 30.0


class GenerateResponse(BaseModel):
    """Provider-independent generation response."""

    provider: str
    model_id: str
    content: str
    usage: dict[str, int] = Field(default_factory=dict)
    raw: dict[str, Any] = Field(default_factory=dict)


class BaseModelProvider(ABC):
    """Abstract base class for all AI model providers."""

    name: str
    is_local: bool

    @abstractmethod
    def is_available(self) -> bool:
        """Return True if the provider endpoint or credentials are available."""

    @abstractmethod
    def list_models(self) -> list[ModelInfo]:
        """Discover or list supported models."""

    @abstractmethod
    def generate(self, request: GenerateRequest) -> GenerateResponse:
        """Execute a completion/chat request."""

    def supports_requirements(self, model: ModelInfo, request: GenerateRequest) -> tuple[bool, str]:
        """Capability negotiation before assigning a task."""
        if request.require_json and not model.capabilities.structured_output:
            return False, f"Model '{model.model_id}' does not advertise structured JSON output."
        if request.require_tools and not model.capabilities.tool_calling:
            return False, f"Model '{model.model_id}' does not advertise tool calling."
        return True, "Compatible"
