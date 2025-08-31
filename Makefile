.PHONY: build up migrate seed test worker

build:
	docker-compose build

up:
	docker-compose up -d

migrate:
	docker-compose exec backend alembic upgrade head

seed:
	docker-compose exec backend python sample_data/seed.py

test:
	docker-compose exec backend pytest

worker:
	docker-compose up worker
