from __future__ import annotations

from dataclasses import dataclass
import os
from typing import Mapping


DEFAULT_MODEL_PATH = "models/Phi-3-Mini-4K-Instruct_Q6_K.gguf"
DEFAULT_N_CTX = 2048
DEFAULT_MAX_TOKENS = 512
DEFAULT_SERVER_NAME = "0.0.0.0"
DEFAULT_SERVER_PORT = 7861
DEFAULT_VERBOSE_MODEL_LOGS = False


def _get_str(env: Mapping[str, str], name: str, default: str) -> str:
    value = env.get(name)
    if value is None or value == "":
        return default
    return value


def _get_int(env: Mapping[str, str], name: str, default: int) -> int:
    value = env.get(name)
    if value is None or value == "":
        return default
    return int(value)


def _get_bool(env: Mapping[str, str], name: str, default: bool) -> bool:
    value = env.get(name)
    if value is None or value == "":
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    model_path: str = DEFAULT_MODEL_PATH
    n_ctx: int = DEFAULT_N_CTX
    max_tokens: int = DEFAULT_MAX_TOKENS
    server_name: str = DEFAULT_SERVER_NAME
    server_port: int = DEFAULT_SERVER_PORT
    verbose_model_logs: bool = DEFAULT_VERBOSE_MODEL_LOGS

    @classmethod
    def from_env(cls, env: Mapping[str, str] | None = None) -> "Settings":
        source = os.environ if env is None else env
        return cls(
            model_path=_get_str(source, "MODEL_PATH", DEFAULT_MODEL_PATH),
            n_ctx=_get_int(source, "N_CTX", DEFAULT_N_CTX),
            max_tokens=_get_int(source, "MAX_TOKENS", DEFAULT_MAX_TOKENS),
            server_name=_get_str(source, "SERVER_NAME", DEFAULT_SERVER_NAME),
            server_port=_get_int(source, "SERVER_PORT", DEFAULT_SERVER_PORT),
            verbose_model_logs=_get_bool(
                source, "VERBOSE_MODEL_LOGS", DEFAULT_VERBOSE_MODEL_LOGS
            ),
        )
