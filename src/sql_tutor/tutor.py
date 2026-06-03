from __future__ import annotations

from .llm_engine import TextGenerationEngine
from .prompts import build_prompt


class SqlTutor:
    def __init__(self, engine: TextGenerationEngine, max_tokens: int) -> None:
        self.engine = engine
        self.max_tokens = max_tokens
        self.chat_history: list[str] = []

    def generate_response(self, user_input: str, history):
        if history is None or not isinstance(history, list):
            history = []

        prompt = build_prompt(user_input)
        response = self.engine.generate(prompt, max_tokens=self.max_tokens)

        if "SELECT" in response or "FROM" in response:
            response = f"```sql\n{response}\n```"

        history.append({"role": "user", "content": user_input})
        history.append({"role": "assistant", "content": response})
        self.chat_history.append(f"Q: {user_input}\nA: {response}\n")

        return history

    def export_chat(self) -> str:
        from .export import export_chat_history

        return export_chat_history(self.chat_history)
