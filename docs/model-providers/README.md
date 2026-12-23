# Model Providers Guide

AQDI Scientia is **model-independent** and defaults to `SCIENTIA_EXECUTION_MODE=local_first`.

## Supported Provider Groups
- **Local**: `ollama`, `llama_cpp`, `vllm`, `huggingface`
- **Indian AI**: `sarvam` (Sarvam AI), `krutrim` (Ola Krutrim)
- **Chinese AI**: `deepseek` (DeepSeek), `qwen` (Alibaba DashScope), `zhipu` (Zhipu GLM), `moonshot` (Moonshot Kimi), `yi` (01.AI Yi)
- **Global**: `anthropic` (Claude), `openai`, `google` (Gemini), `mistral`, `groq`, `openrouter`

## Capability Negotiation & Licensing
Before routing a task, `ModelRouter.negotiate_provider()` checks `supports_requirements()` (JSON output, tool calling) and `SCIENTIA_OFFLINE_MODE`. Never commit API keys or model weights; configure credentials only in local `.env`.
