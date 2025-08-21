.PHONY: dev build migrate seed test clean install

# Development commands
dev:
	docker-compose up --build

dev-detached:
	docker-compose up -d --build

# Installation and setup
install:
	@echo "Setting up RDV SaaS application..."
	docker-compose build
	docker-compose up -d db
	@echo "Waiting for database to be ready..."
	sleep 10
	docker-compose run --rm backend python manage.py migrate
	docker-compose run --rm backend python manage.py seed_data
	@echo "Setup complete! You can now run 'make dev' to start the application."

# Database commands
migrate:
	docker-compose exec backend python manage.py migrate

makemigrations:
	docker-compose exec backend python manage.py makemigrations

seed:
	docker-compose exec backend python manage.py seed_data

# Create superuser
superuser:
	docker-compose exec backend python manage.py createsuperuser

# Testing
test:
	docker-compose exec backend python manage.py test

# Utility commands
shell-backend:
	docker-compose exec backend python manage.py shell

shell-frontend:
	docker-compose exec frontend sh

logs:
	docker-compose logs -f

logs-backend:
	docker-compose logs -f backend

logs-frontend:
	docker-compose logs -f frontend

# Cleanup
clean:
	docker-compose down -v
	docker system prune -f

# Build only
build:
	docker-compose build

# Stop services
stop:
	docker-compose stop

# Restart services
restart:
	docker-compose restart

# Show help
help:
	@echo "Available commands:"
	@echo "  install     - Initial setup (build, migrate, seed)"
	@echo "  dev         - Start development environment"
	@echo "  dev-detached - Start development environment in background"
	@echo "  migrate     - Run database migrations"
	@echo "  seed        - Seed database with sample data"
	@echo "  superuser   - Create Django superuser"
	@echo "  test        - Run backend tests"
	@echo "  logs        - Show all logs"
	@echo "  clean       - Clean up containers and volumes"
	@echo "  stop        - Stop all services"
	@echo "  restart     - Restart all services"

