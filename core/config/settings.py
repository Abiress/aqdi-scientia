"""Configuration settings for AQDI Scientia."""

from __future__ import annotations

from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class ScientiaSettings(BaseSettings):
    """Application settings loaded from environment variables or .env."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    project_root: Path = Field(
        default_factory=lambda: Path(__file__).resolve().parents[2],
    )
    database_url: str = Field(
        default="sqlite:///./scientia.db",
        alias="SCIENTIA_DATABASE_URL",
    )
    execution_mode: Literal["local_first", "offline", "online_preferred"] = Field(
        default="local_first",
        alias="SCIENTIA_EXECUTION_MODE",
    )
    offline_mode: bool = Field(default=False, alias="SCIENTIA_OFFLINE_MODE")

    # Local provider endpoints
    ollama_base_url: str = Field(
        default="http://localhost:11434",
        alias="OLLAMA_BASE_URL",
    )
    llama_cpp_base_url: str = Field(
        default="http://localhost:8080",
        alias="LLAMA_CPP_BASE_URL",
    )
    vllm_base_url: str = Field(
        default="http://localhost:8000",
        alias="VLLM_BASE_URL",
    )

    # Optional online provider credentials (never hardcoded)
    openai_api_key: str = Field(default="", alias="OPENAI_API_KEY")
    openai_base_url: str = Field(
        default="https://api.openai.com/v1",
        alias="OPENAI_BASE_URL",
    )
    anthropic_api_key: str = Field(default="", alias="ANTHROPIC_API_KEY")
    gemini_api_key: str = Field(default="", alias="GEMINI_API_KEY")
    openrouter_api_key: str = Field(default="", alias="OPENROUTER_API_KEY")
    huggingface_token: str = Field(default="", alias="HUGGINGFACE_TOKEN")

    # Optional deployed API key
    scientia_api_key: str = Field(default="", alias="SCIENTIA_API_KEY")

    # Sandbox limits
    sandbox_timeout_seconds: int = Field(
        default=30,
        alias="SCIENTIA_SANDBOX_TIMEOUT_SECONDS",
    )
    sandbox_memory_mb: int = Field(
        default=512,
        alias="SCIENTIA_SANDBOX_MEMORY_MB",
    )

    @property
    def agents_dir(self) -> Path:
        return self.project_root / "agents"

    @property
    def skills_dir(self) -> Path:
        return self.project_root / "skills"

    @property
    def workspaces_dir(self) -> Path:
        return self.project_root / "workspaces"


_settings: ScientiaSettings | None = None


def get_settings() -> ScientiaSettings:
    """Return cached settings instance."""
    global _settings
    if _settings is None:
        _settings = ScientiaSettings()
    return _settings


def reset_settings() -> None:
    """Reset cached settings (useful for tests)."""
    global _settings
    _settings = None
