.DEFAULT_GOAL := help

# A aplicação roda em Docker. O MkDocs também roda em container: a máquina do
# desenvolvedor só precisa de uv (testes, lint e formatação) e Docker.
DOCS_IMAGE ?= schema-check/docs:dev
COMPOSE ?= docker compose -f dev/compose.yml

.PHONY: help build dist start stop remove logs test lint format

help: ## Lista os comandos disponíveis
	@grep -hE '^[a-z-]+:.*?## ' $(MAKEFILE_LIST) \
		| awk -F':.*?## ' '{ printf "  make %-10s %s\n", $$1, $$2 }'

build: ## Constrói a imagem Docker da aplicação
	@$(COMPOSE) build

dist: ## Gera o site estático do MkDocs em site/
	@docker build --quiet --file Dockerfile --target docs --tag $(DOCS_IMAGE) .
	@mkdir -p site
	@docker run --rm --entrypoint mkdocs \
		-v "$(CURDIR)":/docs:ro \
		-v "$(CURDIR)/site":/site \
		$(DOCS_IMAGE) build --clean --strict --site-dir /site

start: ## Sobe a aplicação em Docker, mostra o endereço na rede local e os logs
	@$(COMPOSE) up -d
	@ip=$$(ip route get 1.1.1.1 2>/dev/null | awk '{for(i=1;i<=NF;i++) if($$i=="src"){print $$(i+1); exit}}'); \
		if [ -z "$$ip" ]; then ip=$$(ipconfig getifaddr en0 2>/dev/null); fi; \
		if [ -n "$$ip" ]; then echo "Rede local: http://$$ip:47123"; fi
	@$(MAKE) --no-print-directory logs

stop: ## Para os contêineres da aplicação
	@$(COMPOSE) stop

remove: ## Remove os contêineres da aplicação
	@$(COMPOSE) down --remove-orphans

logs: ## Exibe apenas os logs da aplicação
	@$(COMPOSE) logs -f

test: ## Roda os testes unitários
	@uv run pytest -m "not integration" -q

lint: ## Roda o ruff (lint)
	@uv run ruff check .

format: ## Formata o código Python com ruff
	@uv run ruff format .
