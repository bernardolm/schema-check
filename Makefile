.DEFAULT_GOAL := help

# O MkDocs roda em container (sem instalar na máquina). O NiceGUI roda
# localmente via uv ou em container via Docker Compose.
MKDOCS_IMAGE ?= schema-check/mkdocs:dev
IMAGE ?= schema-check/web
MKDOCS_PORT ?= 13140
WEB_PORT ?= 8123
DOCKER_RUN = docker run --rm -e NO_MKDOCS_2_WARNING=1 --entrypoint mkdocs -v "$(CURDIR)":/docs
COMPOSE = docker compose

.PHONY: help mkdocs-image mkdocs check build web serve clean up down logs test lint lint-format lint-check test-arch test-all

help: ## Lista os comandos disponíveis
	@grep -hE '^[a-z-]+:.*?## ' $(MAKEFILE_LIST) \
		| awk -F':.*?## ' '{ printf "  make %-16s %s\n", $$1, $$2 }'

# --- Documentação (MkDocs) ----------------------------------------------------

mkdocs-image: ## Constrói a imagem do MkDocs com o tema e os plugins do pyproject.toml
	@docker build --quiet --file Dockerfile --target docs --tag $(MKDOCS_IMAGE) . >/dev/null

mkdocs: mkdocs-image ## Executa o MkDocs no container: make mkdocs ARGS="build --strict"
	@$(DOCKER_RUN) $(MKDOCS_IMAGE) $(ARGS)

check: mkdocs-image ## Valida a documentação sem gerar arquivo no repositório
	@$(DOCKER_RUN) $(MKDOCS_IMAGE) build --clean --strict --site-dir /tmp/site

build: mkdocs-image ## Gera o site estático em site/ para conferência local; site/ não é versionado
	@$(DOCKER_RUN) $(MKDOCS_IMAGE) build --clean --strict

serve: mkdocs-image ## Sobe o MkDocs com recarga automática, sem Compose (http://localhost:13140)
	@$(DOCKER_RUN) -p $(MKDOCS_PORT):$(MKDOCS_PORT) $(MKDOCS_IMAGE) \
		serve --dev-addr=0.0.0.0:$(MKDOCS_PORT)

clean: ## Remove o site gerado localmente
	@rm -rf site

# --- Interface web (NiceGUI) --------------------------------------------------

web: ## Roda o NiceGUI localmente (home exibe o conteúdo do site MkDocs)
	@uv run schema-check-web

serve-web: build ## Gera o site MkDocs e sobe o NiceGUI localmente (http://localhost:8080)
	@uv run schema-check-web

# --- Docker Compose (NiceGUI + MkDocs estático) -------------------------------

up: ## Gera o site MkDocs e sobe o NiceGUI via Docker Compose (http://localhost:8080)
	@$(COMPOSE) up -d --build

down: ## Derruba a pilha de documentação e web
	@$(COMPOSE) down

logs: ## Acompanha os logs do container web
	@$(COMPOSE) logs -f web

# --- Testes, linter e arquitetura ---------------------------------------------

test: ## Roda os testes unitários (não-integração)
	@uv run pytest -m "not integration" -q

test-integration: ## Roda testes de integração (exigem Postgres real)
	@uv run pytest -m integration -q

lint: ## Roda o ruff (lint + verificação de formatação)
	@uv run ruff check . && uv run ruff format --check .

lint-format: ## Formata o código com ruff
	@uv run ruff format .

lint-check: ## Apenas verifica a formatação com ruff (não altera arquivos)
	@uv run ruff format --check .

test-arch: ## Testa a arquitetura (regra de dependência das camadas)
	@uv run pytest -m "not integration" -q --tb=short

test-all: ## Roda tudo: lint, testes unitários e teste de arquitetura
	@$(MAKE) lint && $(MAKE) test && $(MAKE) test-arch
