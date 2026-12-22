"""Multi-provider LLM gateway for Danny AI OS.

Providers are only activated when their API key is present. Secrets are read
from environment variables and must never be committed to the repository.
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any

import requests


@dataclass(frozen=True)
class ProviderConfig:
    name: str
    api_key_env: str
    model_env: str
    default_model: str
    base_url: str


PROVIDERS: dict[str, ProviderConfig] = {
    "openai": ProviderConfig("openai", "OPENAI_API_KEY", "OPENAI_MODEL", "gpt-4o-mini", "https://api.openai.com/v1"),
    "gemini": ProviderConfig("gemini", "GEMINI_API_KEY", "GEMINI_MODEL", "gemini-2.5-flash", "https://generativelanguage.googleapis.com/v1beta/openai/"),
    "deepseek": ProviderConfig("deepseek", "DEEPSEEK_API_KEY", "DEEPSEEK_MODEL", "deepseek-chat", "https://api.deepseek.com"),
    "groq": ProviderConfig("groq", "GROQ_API_KEY", "GROQ_MODEL", "llama-3.3-70b-versatile", "https://api.groq.com/openai/v1"),
    "perplexity": ProviderConfig("perplexity", "PERPLEXITY_API_KEY", "PERPLEXITY_MODEL", "sonar", "https://api.perplexity.ai"),
    "huggingface": ProviderConfig("huggingface", "HF_TOKEN", "HF_MODEL", "meta-llama/Meta-Llama-3.1-8B-Instruct", "https://router.huggingface.co/v1"),
    "anthropic": ProviderConfig("anthropic", "ANTHROPIC_API_KEY", "ANTHROPIC_MODEL", "claude-sonnet-4-5", "https://api.anthropic.com/v1"),
}


class ProviderError(RuntimeError):
    """Raised when no configured AI provider can complete a request."""


class AIProviderManager:
    """Selects configured providers and falls back when one is unavailable."""

    def __init__(self, environ: Any = None) -> None:
        self.environ = os.environ if environ is None else environ
        requested = self.environ.get("AI_PROVIDER_ORDER", "groq,gemini,deepseek,openai,anthropic,perplexity,huggingface")
        self.order = [name.strip().lower() for name in requested.split(",") if name.strip()]
        preferred = self.environ.get("AI_DEFAULT_PROVIDER", "").strip().lower()
        if preferred:
            self.order = [preferred] + [name for name in self.order if name != preferred]

    def configured_providers(self) -> list[str]:
        return [
            name for name in self.order
            if name in PROVIDERS and self.environ.get(PROVIDERS[name].api_key_env, "").strip()
        ]

    def status(self) -> dict[str, str]:
        return {
            name: ("configured" if self.environ.get(config.api_key_env, "").strip() else "needs_api_key")
            for name, config in PROVIDERS.items()
        }

    def generate(self, prompt: str, *, system_prompt: str = "You are Danny AI OS, a helpful personal assistant.") -> str:
        if not prompt.strip():
            raise ValueError("prompt must not be empty")

        configured = self.configured_providers()
        if not configured:
            raise ProviderError(
                "No AI provider is configured. Add at least one provider API key to your local .env file."
            )

        failures: list[str] = []
        for name in configured:
            try:
                return self._generate_with(name, prompt, system_prompt)
            except Exception as exc:  # Continue to the next configured provider.
                failures.append(f"{name}: {type(exc).__name__}: {exc}")

        raise ProviderError("All configured AI providers failed. " + " | ".join(failures))

    def _generate_with(self, name: str, prompt: str, system_prompt: str) -> str:
        config = PROVIDERS[name]
        api_key = self.environ[config.api_key_env].strip()
        model = self.environ.get(config.model_env, config.default_model).strip() or config.default_model

        if name == "anthropic":
            response = requests.post(
                f"{config.base_url}/messages",
                headers={
                    "x-api-key": api_key,
                    "anthropic-version": "2023-06-01",
                    "content-type": "application/json",
                },
                json={
                    "model": model,
                    "max_tokens": int(self.environ.get("ANTHROPIC_MAX_TOKENS", "1024")),
                    "system": system_prompt,
                    "messages": [{"role": "user", "content": prompt}],
                },
                timeout=45,
            )
            response.raise_for_status()
            payload = response.json()
            return "".join(
                block.get("text", "") for block in payload.get("content", [])
                if block.get("type") == "text"
            ).strip()

        from openai import OpenAI

        client = OpenAI(api_key=api_key, base_url=config.base_url, timeout=45, max_retries=0)
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt},
            ],
        )
        content = response.choices[0].message.content
        if not content:
            raise ProviderError(f"{name} returned an empty response")
        return content.strip()


def get_provider_manager() -> AIProviderManager:
    """Create a manager using the current process environment."""
    return AIProviderManager()
