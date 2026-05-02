.PHONY: makemigrations migrate build down up build-no-cache showmigrations

build:
	docker-compose build

build-no-cache:
	docker-compose build --no-cache

up:
	docker-compose up

down:
	docker-compose down

makemigrations:
	docker-compose exec web python manage.py makemigrations

db-migrate:
	docker-compose exec web python manage.py migrate

db-migrate-rollback:
	docker-compose exec web python manage.py migrate core 0001

showmigrations:
	docker-compose exec web python manage.py showmigrations

shell:
	docker-compose exec web python manage.py shell
