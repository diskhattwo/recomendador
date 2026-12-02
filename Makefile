DB_PATH ?= instance/datos.db

.PHONY: run test grade lint docker-build docker-run docker-test docker-grade clean-db help

PYTHON ?= python3
VENV = .venv
BIN = $(VENV)/bin

help:
	@echo "Targets: run, test, grade, lint, docker-build, docker-run, docker-test, docker-grade, clean-db"

run:
	$(PYTHON) -m src.app

test:
	PYTHONPATH=. $(PYTHON) -m pytest tests/ -v --tb=short

grade:
	PYTHONPATH=. $(PYTHON) grade.py

lint:
	$(PYTHON) -m ruff check src/
	$(PYTHON) -m radon cc src -s -a

docker-build:
	docker build -t lab1-2026-api .

docker-run:
	docker run --rm -p 5000:5000 --env-file .env lab1-2026-api

# Ejecuta los tests (pytest) dentro de un contenedor Docker (sin grading completo).
docker-test:
	docker run --rm -v "$(CURDIR)":/app -w /app -e PYTHONPATH=/app python:3.10-slim bash -c "pip install -q --no-cache-dir -r requirements.txt && python -m pytest tests/ -v --tb=short && rm -f :memory:"

# Ejecuta make grade dentro de un contenedor (monta el directorio actual; no requiere venv local).
docker-grade:
	docker run --rm -v "$(CURDIR)":/app -w /app -e PYTHONPATH=/app python:3.10-slim bash -c "pip install -q --no-cache-dir -r requirements.txt && python grade.py && rm -f :memory:"

# Borra la base SQLite para empezar de cero con datos vacíos (path por defecto: instance/datos.db).
clean-db:
	@rm -f $(DB_PATH)
	@echo "Base de datos eliminada (si existía)."

# Monitorea cambios en Python y relanza make run automáticamente sin dependencias externas.
watch:
	@echo "watching src/ and tests/ with polling (Ctrl+C para detener)"
	@OLD_SUM=""; \
	while true; do \
		NEW_SUM=$$(find src tests -name '*.py' -print0 | sort -z | xargs -0 sha256sum 2>/dev/null | sha256sum | awk '{print $$1}'); \
		if [ "$$OLD_SUM" != "$$NEW_SUM" ]; then \
			if [ "$$OLD_SUM" != "" ]; then make run; fi; \
			OLD_SUM="$$NEW_SUM"; \
		fi; \
		sleep 1; \
	done
