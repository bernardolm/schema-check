# schema-check

Ferramenta de coleta e correção de instrumentos de Terapia do Esquema para pesquisa de mestrado.

## Documentação

O site em [`./docs/`](docs/) reúne a documentação do **propósito do projeto**: estudo, pesquisa e ética, glossário e regras de negócio.

A documentação técnica fica na raiz do repositório:

| Arquivo | Conteúdo |
|---|---|
| [`SPECS.md`](SPECS.md) | Escopo, requisitos, infraestrutura e etapas |
| [`ARCHITECTURE.md`](ARCHITECTURE.md) | Camadas, domínio, interface web, testes e qualidade |
| [`SECURITY.md`](SECURITY.md) | Conexão, credenciais, criptografia, backup e auditoria |

O site é gerado com MkDocs e exibido pela interface NiceGUI em `http://localhost:47123`. A home (`/`) redireciona para `/docs/index.html`. O contêiner publica a porta em todas as interfaces, então o mesmo site responde na rede local em `http://<ip-da-máquina>:47123`.

---

## Mecânica do projeto

### Pré-requisitos

- [uv](https://github.com/astral-sh/uv) — testes, lint e formatação
- Docker e Docker Compose — aplicação e geração do site
- GNU Make

### Comandos

| Comando | O que faz |
|---|---|
| `make help` | Lista os comandos disponíveis |
| `make build` | Constrói a imagem Docker da aplicação |
| `make dist` | Gera o site estático do MkDocs em `site/` |
| `make start` | Sobe a aplicação em Docker, mostra o endereço na rede local e exibe os logs |
| `make stop` | Para os contêineres da aplicação |
| `make remove` | Remove os contêineres da aplicação |
| `make logs` | Exibe apenas os logs da aplicação |
| `make test` | Roda os testes unitários |
| `make lint` | Roda o ruff |
| `make format` | Formata o código Python com ruff |

Fluxo típico:

```bash
make dist     # gera o site em site/ para conferência local
make build    # constrói a imagem Docker
make start    # sobe em http://localhost:47123 e mostra os logs
make logs     # mostra os logs quando quiser
make stop     # para os contêineres
```

O MkDocs roda exclusivamente em container — não é preciso instalar na máquina. O Compose fica em [`dev/compose.yml`](dev/compose.yml); não há `docker-compose.yml` na raiz.

### Acesso de outro computador

O contêiner publica a porta em todas as interfaces da máquina, então o site responde em `http://localhost:47123` e em `http://<ip-da-máquina>:47123` — por exemplo `http://192.168.0.12:47123`. O `make start` imprime esse endereço.

Se a máquina local responde e outra não, a causa é de rede, não do site. Na ordem:

1. **Confirme no próprio servidor:** `curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:47123/` deve devolver `200`.
2. **Confirme o IP certo:** `hostname -I` no Linux e teste o IP indicado com o mesmo `curl`.
3. **Confirme a publicação da porta:** `docker ps` deve mostrar `0.0.0.0:47123->47123/tcp`. Se mostrar `127.0.0.1:47123->47123/tcp`, a porta está presa ao localhost.
4. **Libere no firewall do servidor:** `sudo ufw allow 47123/tcp` e `sudo ufw reload`. Redes de convidados e roteadores com isolamento de clientes também bloqueiam a comunicação entre máquinas.
5. **Docker instalado via snap** não publica porta para fora da máquina; use o Docker do repositório oficial.
6. **Proxy automático no cliente** (WPAD/PAC) manda `http://192.168.0.12` para o proxy: desligue a descoberta automática ou exclua a rede local do proxy.
7. **Servidor com duas interfaces na mesma sub-rede** (cabo e Wi-Fi) gera ARP flux e rota ambígua — resposta sai pela interface errada. Deixe uma interface só na sub-rede, ou aplique `arp_ignore=1` e `arp_announce=2`.

O `mkdocs.yml` não define `site_url` de propósito: o site usa só caminhos relativos e funciona por qualquer host ou IP.

### Estrutura de pastas

```
schema-check/
├─ README.md              # este arquivo: mecânica do projeto
├─ SPECS.md               # escopo, requisitos, infraestrutura e etapas
├─ ARCHITECTURE.md        # arquitetura Cosmic Python e interface web
├─ SECURITY.md            # segurança da infraestrutura e dos dados
├─ Dockerfile             # estágio docs (MkDocs) + estágio app (NiceGUI)
├─ Makefile               # build, dist, start, stop, remove, test, lint, format
├─ mkdocs.yml             # configuração do site de documentação
├─ pyproject.toml         # dependências, grupo docs (MkDocs), ruff e pytest
├─ uv.lock                # travamento de dependências
├─ dev/
│  └─ compose.yml         # sobe a aplicação em Docker na porta 47123
├─ docs/                  # SOMENTE documentação do propósito do projeto
│  ├─ estudo/             # contexto, fundamento, instrumentos, pontuação, referências
│  ├─ pesquisa/           # ética, CEP, licenciamento, CFP/SATEPSI, vínculo
│  ├─ glossario/          # termos, siglas e notação
│  └─ regras-de-negocio/  # fase 1 — em preparação
├─ site/                  # site estático gerado pelo MkDocs (não versionado)
├─ src/schema_check/      # código da aplicação (Cosmic Python)
│  ├─ domain/             # esquemas, domínios, protocolos, sessão, estudo
│  └─ entrypoints/
│     ├─ cli.py           # Rich (CLI do pesquisador)
│     └─ web/             # NiceGUI (interface web e documentação)
└─ tests/                 # testes unitários
```

### Regras importantes

- Nenhum item licenciado (YSQ-S3, Lifetraps) entra no repositório, em logs ou em exports de código.
- Não há telemetria, analytics nem chamadas a serviços de terceiros.
- Testes de integração exigem um PostgreSQL real, nunca SQLite.
- O banco de itens licenciado é carregado em runtime e mantido fora do controle de versão.
- O framework web é **NiceGUI**. O domínio não depende dele (arquitetura Cosmic Python).
