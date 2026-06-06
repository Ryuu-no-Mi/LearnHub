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

ps:
	docker-compose ps

clean:
	docker-compose down -v --rmi all --remove-orphans

shell-postgres:
	docker exec -it learnhub-postgres psql -U learnhub -d learnhub

shell-redis:
	docker exec -it learnhub-redis redis-cli

.PHONY: up down build logs logs-auth ps clean shell-postgres shell-redis