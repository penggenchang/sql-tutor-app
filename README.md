# SQL Tutor App (Powered by Phi-3)

A local Gradio app for practicing SQL with a GGUF model loaded through
`llama-cpp-python`. The app runs offline once the model file is available on
disk.

![SQL Tutor Interface](images/Interface_initial.png)

## Project Structure

```text
app.py                    # Thin runtime entrypoint
src/sql_tutor/            # Application package
tests/                    # Unit tests
docs/architecture.md      # Runtime and module architecture
```

## Local Setup

Create and activate a virtual environment, then install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Model File

Place the local GGUF model at:

```text
models/Phi-3-Mini-4K-Instruct_Q6_K.gguf
```

The model file is intentionally ignored by Git and Docker context rules. The
app will create the `models` directory if needed, but it will not download a
model.

## Run the App

```powershell
python app.py
```

By default, the app launches on:

```text
http://0.0.0.0:7861
```

## Environment Variables

| Name | Default | Description |
| --- | --- | --- |
| `MODEL_PATH` | `models/Phi-3-Mini-4K-Instruct_Q6_K.gguf` | Path to the local GGUF model. |
| `N_CTX` | `2048` | Context window passed to llama-cpp-python. |
| `MAX_TOKENS` | `512` | Maximum generated tokens per response. |
| `SERVER_NAME` | `0.0.0.0` | Gradio server bind address. |
| `SERVER_PORT` | `7861` | Gradio server port. |
| `VERBOSE_MODEL_LOGS` | `false` | Enables verbose llama-cpp-python logs when true. |

## Run Tests

Tests do not require the GGUF model and do not initialize `llama-cpp-python`.

```powershell
python -m pytest
```

## Developer Workflow

Run the same quality checks locally that run in GitHub Actions:

```powershell
python -m pytest
python -m ruff check .
python -m ruff format .
python -m ruff format --check .
```

GitHub Actions runs tests, Ruff linting, and Ruff formatting checks on pushes
and pull requests.

## Docker

Build the image:

```powershell
docker build -t sql-tutor-app .
```

Run the container with the model directory mounted:

```powershell
docker run --rm -p 7861:7861 -v ${PWD}\models:/app/models sql-tutor-app
```

The container still starts the app with:

```text
python app.py
```
