# Infraestrutura e execução

A aplicação roda em **Docker Compose**. O **Postgres é externo ao compose** — já existe e é compartilhado, e a aplicação se conecta a ele pela rede.

## Imagem de produção

O Dockerfile constrói a imagem em dois estágios:

1. **Build:** o MkDocs Material, com o plugin awesome-nav, gera o site estático a partir de `docs/`.
2. **Site:** Starlette/uvicorn serve os arquivos gerados (`web_server.py`).

## Como a aplicação alcança o Postgres

```mermaid
flowchart TD
    A{"O Postgres roda em contêiner?"}
    A -- "Sim" --> B["Rede Docker compartilhada<br/>conectar pelo nome do serviço"]
    A -- "Não" --> C{"Está na mesma máquina?"}
    C -- "Sim" --> D["host.docker.internal<br/>não use 127.0.0.1"]
    C -- "Não" --> E["IP fixo + TLS<br/>sslmode=verify-full"]
```

Preferir nome de serviço ou `host.docker.internal` a IP: endereço IP muda, nome não. E, se o Postgres estiver em outra máquina, o tráfego carrega dados de saúde — TLS deixa de ser recomendação e passa a ser requisito.

> **macOS:** contêineres não alcançam o `localhost` do host. Para um Postgres rodando fora do Docker na mesma máquina, use `host.docker.internal` — `127.0.0.1` aponta para o próprio contêiner e a conexão falha.

## Servidor web

O `web_server.py` serve o site estático gerado pelo MkDocs usando Starlette e uvicorn. Não há autenticação própria: é um site local de documentação, servido por Docker no computador do pesquisador.

Uso:
```
uvicorn web_server:app --host 0.0.0.0 --port 13140
```

## Desenvolvimento com Docker Compose

A pilha de desenvolvimento sobe o MkDocs com recarregamento automático na mesma porta usada em produção (13140):

```mermaid
flowchart TD
    subgraph compose["Docker Compose"]
        APP["mkdocs serve<br/>volume docs/ montado<br/>recarga automática"]
    end

    Browser[("Navegador<br/>localhost:13140")]

    Browser --> APP
```

Comandos úteis:

- `make mkdocs-image` — constrói a imagem do MkDocs.
- `make build` — gera o site em `site/` para conferência local.
- `make serve` — sobe o site com recarga automática, sem Compose.
- `make run` — sobe a pilha de desenvolvimento em segundo plano (Compose).
- `make stop` — derruba a pilha de desenvolvimento.
- `make test-build` / `make test-serve` — constrói e sobe a imagem de produção localmente.
