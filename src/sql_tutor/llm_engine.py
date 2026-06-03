from __future__ import annotations

from pathlib import Path
from typing import Protocol

from .config import Settings


class TextGenerationEngine(Protocol):
    def generate(self, prompt: str, max_tokens: int) -> str:
        """Generate text for a completed prompt."""


class LlamaCppEngine:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self._llm = None

    def _load(self):
        if self._llm is not None:
            return self._llm

        model_path = Path(self.settings.model_path)
        model_path.parent.mkdir(parents=True, exist_ok=True)
        if not model_path.exists():
            raise FileNotFoundError(f"Model file not found at {model_path}")

        print("Loading model...")
        from llama_cpp import Llama

        self._llm = Llama(
            model_path=str(model_path),
            n_ctx=self.settings.n_ctx,
            verbose=self.settings.verbose_model_logs,
        )
        print("Model loaded.")
        return self._llm

    def generate(self, prompt: str, max_tokens: int) -> str:
        llm = self._load()
        output = llm(
            prompt,
            max_tokens=max_tokens,
            stop=["User:", "AI:"],
            echo=False,
        )
        return output["choices"][0]["text"].strip()
