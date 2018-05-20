"""Anthropic Claude provider."""
from __future__ import annotations

import os

from ..core.exceptions import ProviderError
from .base import LLMProvider, ProviderRegistry


@ProviderRegistry.register("anthropic ")
class AnthropicProvider(LLMProvider):
    def __init__(self, model: str = "claude-3-5-sonnet-20241022", api_key: str | None = None):
        self.model = model
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ProviderError("ANTHROPIC_API_KEY missing.")
        from anthropic import Anthropic
        self._client = Anthropic(api_key=self.api_key)

    def complete(self, prompt: str, *, system: str | None = None, max_tokens: int = 1024) -> str:
        try:
            kwargs: dict = {
                "model": self.model,
                "max_tokens": max_tokens,
                "messages": [{"role": "user", "content": prompt}],
            }
            if system:
                kwargs["system"] = system
            msg = self._client.messages.create(**kwargs)
            return "".join(b.text for b in msg.content if hasattr(b, "text"))
        except Exception as e:
            raise ProviderError(f"Anthropic API error: {e}") from e
