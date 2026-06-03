# Architecture

This app is organized as a small Python package with a thin root entrypoint.
The current PR keeps the existing Gradio experience and local GGUF model flow,
while separating runtime concerns so prompt and export behavior can be tested
without loading the model.

## Modules

`app.py`

The runtime entrypoint. It loads environment-backed settings, creates the
llama-cpp engine, creates the SQL tutor service, builds the Gradio UI, and
launches the server.

`src/sql_tutor/config.py`

Defines `Settings` and reads configuration from environment variables with
defaults. This module has no dependency on Gradio or llama-cpp-python.

`src/sql_tutor/llm_engine.py`

Contains the local llama-cpp-python adapter. It validates the configured model
path and imports `llama_cpp.Llama` only when generation is requested.

`src/sql_tutor/prompts.py`

Builds the SQL tutor prompt. This is intentionally pure and testable.

`src/sql_tutor/tutor.py`

Coordinates prompt construction, model generation, response formatting, chat
history updates, and chat export.

`src/sql_tutor/presets.py`

Stores the preset SQL practice questions used by the dropdown.

`src/sql_tutor/export.py`

Writes chat history to a text file and returns the path for Gradio download.

`src/sql_tutor/ui.py`

Builds the Gradio interface and wires UI events to the tutor service.

## Runtime Flow

1. `python app.py` starts the application.
2. `Settings.from_env()` reads configuration.
3. `LlamaCppEngine` is created, but the model is not loaded yet.
4. `SqlTutor` receives the engine and generation settings.
5. `build_ui()` creates the Gradio Blocks interface.
6. Gradio launches on the configured host and port.
7. On the first submitted question, the engine validates and loads the local
   GGUF model, generates a response, and returns the updated chat history.

## Scope

This PR does not add retrieval, SQL query evaluation, database storage, or
external API integrations. The app remains a local model powered SQL tutor.
