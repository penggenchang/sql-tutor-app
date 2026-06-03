from src.sql_tutor.config import Settings


def test_settings_defaults():
    settings = Settings.from_env({})

    assert settings.model_path == "models/Phi-3-Mini-4K-Instruct_Q6_K.gguf"
    assert settings.n_ctx == 2048
    assert settings.max_tokens == 512
    assert settings.server_name == "0.0.0.0"
    assert settings.server_port == 7861
    assert settings.verbose_model_logs is False


def test_settings_reads_environment_values():
    settings = Settings.from_env(
        {
            "MODEL_PATH": "models/custom.gguf",
            "N_CTX": "4096",
            "MAX_TOKENS": "256",
            "SERVER_NAME": "127.0.0.1",
            "SERVER_PORT": "9000",
            "VERBOSE_MODEL_LOGS": "true",
        }
    )

    assert settings.model_path == "models/custom.gguf"
    assert settings.n_ctx == 4096
    assert settings.max_tokens == 256
    assert settings.server_name == "127.0.0.1"
    assert settings.server_port == 9000
    assert settings.verbose_model_logs is True
