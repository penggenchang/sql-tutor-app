from __future__ import annotations

from pathlib import Path
from typing import Iterable


DEFAULT_EXPORT_PATH = "chat_history.txt"


def export_chat_history(
    chat_history: Iterable[str], file_path: str | Path = DEFAULT_EXPORT_PATH
) -> str:
    path = Path(file_path)
    with path.open("w", encoding="utf-8") as file:
        file.writelines(chat_history)
    return str(path)
