.PHONY: install run test lint format migrate revision docker-up docker-down

install:
	python -m pip install -r requirements-dev.txt

run:
	python -m app.main

test:
	pytest -q

lint:
	ruff check .

format:
	ruff format .
	ruff check . --fix

migrate:
	alembic upgrade head

revision:
	alembic revision --autogenerate -m "$(m)"

docker-up:
	docker compose up -d --build

docker-down:
	docker compose down
