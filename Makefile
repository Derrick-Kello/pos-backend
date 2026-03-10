.PHONY: help build up down restart logs shell db-shell init-db test clean

help:
	@echo "POS System - Docker Commands"
	@echo "============================"
	@echo "make build       - Build Docker images"
	@echo "make up          - Start all services"
	@echo "make down        - Stop all services"
	@echo "make restart     - Restart all services"
	@echo "make logs        - View logs"
	@echo "make shell       - Access API container shell"
	@echo "make db-shell    - Access PostgreSQL shell"
	@echo "make init-db     - Initialize database with sample data"
	@echo "make test        - Run API tests"
	@echo "make clean       - Remove all containers and volumes"
	@echo "make dev         - Start development environment"
	@echo "make prod        - Start production environment"

build:
	docker-compose build

up:
	docker-compose up -d

down:
	docker-compose down

restart:
	docker-compose restart

logs:
	docker-compose logs -f

shell:
	docker-compose exec api bash

db-shell:
	docker-compose exec postgres psql -U postgres -d pos_database

init-db:
	docker-compose exec api python init_db.py

test:
	docker-compose exec api python test_api.py

clean:
	docker-compose down -v
	docker system prune -f

dev:
	docker-compose -f docker-compose.dev.yml up -d
	@echo "Development environment started!"
	@echo "API: http://localhost:8000"
	@echo "Docs: http://localhost:8000/docs"
	@echo "PgAdmin: http://localhost:5050"

prod:
	docker-compose -f docker-compose.prod.yml up -d
	@echo "Production environment started!"

backup:
	docker-compose exec postgres pg_dump -U postgres pos_database > backup_$$(date +%Y%m%d_%H%M%S).sql
	@echo "Database backup created"

restore:
	@read -p "Enter backup file name: " file; \
	docker-compose exec -T postgres psql -U postgres -d pos_database < $$file

status:
	docker-compose ps

stats:
	docker stats pos_api pos_postgres
