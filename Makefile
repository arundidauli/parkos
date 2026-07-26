.PHONY: help setup dev test up down migrate createsuperuser shell

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

setup: ## Install all dependencies and run migrations
	cd backend && source ../venv/bin/activate && pip install -r requirements/dev.txt
	cd frontend && npm install
	$(MAKE) migrate

dev: ## Start both backend and frontend dev servers
	cd backend && source ../venv/bin/activate && python manage.py runserver &
	cd frontend && npm run dev

test: ## Run all tests
	cd backend && source ../venv/bin/activate && pytest -v
	cd frontend && npm run test:run

up: ## Start Docker services
	docker-compose up -d

down: ## Stop Docker services
	docker-compose down

migrate: ## Run Django migrations
	cd backend && source ../venv/bin/activate && python manage.py migrate

createsuperuser: ## Create Django superuser
	cd backend && source ../venv/bin/activate && python manage.py createsuperuser

shell: ## Open Django shell
	cd backend && source ../venv/bin/activate && python manage.py shell
