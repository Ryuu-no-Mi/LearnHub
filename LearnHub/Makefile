up:
	docker-compose up -d

down:
	docker-compose down

build:
	docker-compose build

logs:
	docker-compose logs -f

logs-auth:
	docker-compose logs -f auth-service

logs-courses:
	docker-compose logs -f courses-service

logs-payments:
	docker-compose logs -f payments-service

logs-ai:
	docker-compose logs -f ai-service

restart:
	docker-compose restart

stop:
	docker-compose down -v

ps:
	docker-compose ps

clean:
	docker-compose down -v --rmi all --remove-orphans

rebuild:
	docker-compose down -v
	docker-compose build --no-cache
	docker-compose up -d

shell-postgres:
	docker exec -it learnhub-postgres psql -U learnhub -d auth_db

shell-redis:
	docker exec -it learnhub-redis redis-cli

init-db:
	docker exec -it learnhub-postgres psql -U learnhub -c "CREATE DATABASE auth_db;"
	docker exec -it learnhub-postgres psql -U learnhub -c "CREATE DATABASE courses_db;"
	docker exec -it learnhub-postgres psql -U learnhub -c "CREATE DATABASE payments_db;"
	docker exec -it learnhub-postgres psql -U learnhub -c "CREATE DATABASE ai_db;"

.PHONY: up down build logs restart stop ps clean rebuild shell-postgres shell-redis init-db