# Contributing

## Local Environment

Create a virtual environment and install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Branch Workflow

Create a focused branch from the latest main branch, keep changes scoped to one
purpose, and open a pull request for review.

## Quality Checks

Run tests:

```powershell
python -m pytest
```

Run linting:

```powershell
python -m ruff check .
```

Format code:

```powershell
python -m ruff format .
```

Check formatting:

```powershell
python -m ruff format --check .
```

## PR Checklist

- Tests pass locally.
- Ruff linting passes locally.
- Ruff formatting check passes locally.
- App behavior is unchanged unless the PR explicitly targets behavior.
- No model files, generated caches, or local secrets are committed.
