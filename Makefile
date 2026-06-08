.PHONY: test lint format format-check check

test:
	python -m pytest

lint:
	python -m ruff check .

format:
	python -m ruff format .

format-check:
	python -m ruff format --check .

check: test lint format-check
