.PHONY: run
run:
	poetry run uvicorn src.adsgeneration.main:app

.PHONY: dev
dev:
	poetry run uvicorn src.adsgeneration.main:app --reload

.PHONY: load_models
load_models:
	poetry run python scripts/load_llm_models.py

.PHONY: install
install:
	poetry install

.PHONY: build
build:
	poetry build
	