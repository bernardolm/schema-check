# schema-check

Ferramenta de coleta e correção de instrumentos de Terapia do Esquema para pesquisa de mestrado.

## Documentação do projeto

Toda a base teórica, documentação sobre o estudo, referências, glossário, especificação técnica, regras de negócio, conformidade e pesquisa estão na pasta [`./docs/`](docs/), servida por um website estático gerado com MkDocs e exibido na home da interface web (NiceGUI).

Acesse o website localmente:

```bash
make build        # gera o site estático do MkDocs em site/
make web          # sobe o NiceGUI em http://localhost:8080 (home mostra o conteúdo do MkDocs)
```

Ou via Docker Compose:

```bash
make up           # gera o site e sobe o NiceGUI em http://localhost:8080
make down         # derruba a pilha
```

---

## Mecânica do projeto

O repositório está na **fase 0 — documentação**. Ainda não existe código de aplicação, banco de itens nem motor de escore. Esta seção concentra apenas a mecânica de desenvolvimento e operação: como gerar o website, usar o Docker e rodar os comandos do Makefile.

### Pré-requisitos

- [uv](https://github.com/astral-sh/uv) (gerenciador de Python)
- Docker e Docker Compose
- GNU Make

### Makefile — comandos disponíveis

| Comando | O que faz |
|---|---|
| `make help` | Lista todos os comandos disponíveis |
| `make test` | Roda os testes unitários (não-integração) |
| `make test-integration` | Roda testes de integração (exigem Postgres real) |
| `make lint` | Roda ruff (lint + verificação de formatação) |
| `make lint-format` | Formata o código com ruff |
| `make lint-check` | Apenas verifica a formatação (não altera arquivos) |
| `make test-arch` | Testa a arquitetura (regra de dependência das camadas) |
| `make test-all` | Roda lint + testes unitários + teste de arquitetura |

### Website de documentação (MkDocs)

Todo o conteúdo de `./docs/` é servido por um website estático gerado com MkDocs. O MkDocs roda exclusivamente em container — não é necessário instalá-lo na máquina.

| Comando | O que faz |
|---|---|
| `make mkdocs-image` | Constrói a imagem do MkDocs com tema e plugins |
| `make check` | Valida a documentação (build estrito em /tmp, não grava no repo) |
| `make build` | Gera o site estático em `site/` para conferência local |
| `make serve` | Sobe o MkDocs com recarga automática em `http://localhost:13140` |
| `make clean` | Remove o site gerado localmente (`site/`) |

### Interface web (NiceGUI)

O NiceGUI é o framework web do pesquisador. Sua home (`/`) exibe o conteúdo do website gerado pelo MkDocs.

| Comando | O que faz |
|---|---|
| `make web` | Roda o NiceGUI localmente em `http://localhost:8123` |
| `make serve-web` | Gera o site MkDocs e sobe o NiceGUI localmente |

### Docker — pilha completa (MkDocs estático + NiceGUI)

| Comando | O que faz |
|---|---|
| `make up` | Gera o site MkDocs e sobe o NiceGUI via Docker Compose em `http://localhost:8080` |
| `make down` | Derruba a pilha |
| `make logs` | Acompanha os logs do container web |

### Estrutura de pastas

```
schema-check/
├─ README.md              # este arquivo: mecânica do projeto
├─ Dockerfile             # imagem de produção: MkDocs build + NiceGUI
├─ docker-compose.yml     # sobe o NiceGUI servindo o conteúdo MkDocs
├─ Makefile               # comandos de build, teste, lint, docs, web
├─ mkdocs.yml             # configuração do website de documentação
├─ pyproject.toml         # dependências e grupo docs (mkdocs)
├─ uv.lock                # travamento de dependências
├─ docs/                  # TODA a documentação teórica/pesquisa/estudo
│  ├─ estudo/             # estudo de mestrado, contexto, fundamento, instrumentos, pontuação, princípios, referências
│  ├─ pesquisa/           # ética, CEP, licenciamento, CFP/SATEPSI, vínculo terapêutico
│  ├─ glossario/          # termos, siglas e notação
│  ├─ especificacao/      # escopo, requisitos, arquitetura Cosmic Python, infraestrutura, etapas
│  ├─ regras-de-negocio/  # fase 1 — em preparação
│  ├─ conformidade/       # segurança da infraestrutura
│  └─ tecnico/            # arquitetura Cosmic Python, estratégia de testes
├─ site/                  # site estático gerado pelo MkDocs (não versionado)
├─ src/schema_check/      # código da aplicação (Cosmic Python)
│  ├─ domain/             # entidades, VOs, regras, escores (puro, sem framework)
│  ├─ service_layer/      # casos de uso, UoW, comandos
│  ├─ adapters/           # ORM, repositórios, exportação
│  └─ entrypoints/
│     ├─ cli.py           # Rich (CLI do pesquisador)
│     └─ web/             # NiceGUI (interface web do pesquisador)
└─ tests/                 # testes unitários, integração e e2e
```

### Regras importantes

- Nenhum item licitado (YSQ-S3, Lifetraps) entra no repositório, em logs ou em exports de código.
- Não há telemetria, analytics nem chamadas a serviços de terceiros.
- Testes de integração exigem um Postgres real, nunca SQLite.
- O banco de itens licenciado é carregado em runtime e mantido fora do controle de versão.
- O framework web é **NiceGUI**. O domínio não depende dele (arquitetura Cosmic Python).
