.PHONY: setup up down check test-integration plan accept

setup:
	uv sync --locked

up:
	docker compose up -d --wait

down:
	docker compose down

check:
	uv run ruff format --check .
	uv run ruff check .
	uv run mypy
	uv run python scripts/render_planning.py --check
	uv run pytest -m "not integration"

test-integration:
	uv run pytest -m integration

plan:
	uv run python scripts/render_planning.py

accept:
	uv run acprl phase0 accept
