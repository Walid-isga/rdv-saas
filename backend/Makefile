.PHONY: dev build migrate seed test clean

# Development commands
dev:
	docker-compose up --build

dev-detached:
	docker-compose up -d --build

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
shell:
	docker-compose exec backend python manage.py shell

logs:
	docker-compose logs -f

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

