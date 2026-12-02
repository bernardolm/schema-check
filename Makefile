.DEFAULT_GOAL := help

# A aplicação roda em Docker. O MkDocs também roda em container: a máquina do
# desenvolvedor só precisa de uv (testes, lint e formatação) e Docker.
IMAGE ?= schema-check/web:dev
DOCS_IMAGE ?= schema-check/docs:dev
COMPOSE ?= docker compose -f dev/compose.yml

.PHONY: help build dist start stop remove test lint format

help: ## Lista os comandos disponíveis
	@grep -hE '^[a-z-]+:.*?## ' $(MAKEFILE_LIST) \
		| awk -F':.*?## ' '{ printf "  make %-10s %s\n", $$1, $$2 }'

build: ## Constrói a imagem Docker da aplicação
	@docker build --file Dockerfile --target app --tag $(IMAGE) .

dist: ## Gera o site estático do MkDocs em site/
	@docker build --quiet --file Dockerfile --target docs --tag $(DOCS_IMAGE) .
	@mkdir -p site
	@docker run --rm --entrypoint mkdocs \
		-v "$(CURDIR)":/docs:ro \
		-v "$(CURDIR)/site":/site \
		$(DOCS_IMAGE) build --clean --strict --site-dir /site

start: build ## Sobe a aplicação em Docker em http://localhost:47123
	@$(COMPOSE) up -d --no-build

stop: ## Para os contêineres da aplicação
	@$(COMPOSE) stop

remove: ## Remove os contêineres da aplicação
	@$(COMPOSE) down --remove-orphans

test: ## Roda os testes unitários
	@uv run pytest -m "not integration" -q

lint: ## Roda o ruff (lint)
	@uv run ruff check .

format: ## Formata o código Python com ruff
	@uv run ruff format .
