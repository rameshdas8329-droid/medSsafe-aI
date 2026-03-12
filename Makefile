# MedSafe AI Makefile

.PHONY: help install start test clean docker-up docker-down

help:
	@echo "MedSafe AI - Available Commands:"
	@echo "  make install      - Install dependencies"
	@echo "  make start        - Start the application"
	@echo "  make test         - Run tests"
	@echo "  make clean        - Clean temporary files"
	@echo "  make docker-up    - Start Docker services"
	@echo "  make docker-down  - Stop Docker services"

install:
	python -m venv venv
	./venv/bin/pip install -r requirements.txt
	cp .env.example .env
	@echo "✅ Installation complete!"

start:
	./venv/bin/streamlit run app/main.py

test:
	./venv/bin/pytest tests/ -v --cov=app --cov-report=html

clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name ".pytest_cache" -delete
	find . -type d -name "htmlcov" -delete
	rm -rf .streamlit/cache

docker-up:
	docker-compose -f docker/docker-compose.yml up -d

docker-down:
	docker-compose -f docker/docker-compose.yml down

init-db:
	python scripts/init_db.py
