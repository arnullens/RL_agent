.PHONY: run test clean

run:
	uv run python main.py

test:
	uv run pytest
