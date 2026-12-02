# Arquitetura

## Camadas e regra de dependência

```
entrypoints/        CLI (Rich), web (a definir)
service_layer/      casos de uso, UoW, comandos
domain/             entidades, VOs, regras, escores
adapters/           ORM, repositórios, exportação
```

A seta de dependência aponta **sempre para dentro**:

- `domain` não importa nada de fora. Nem SQLAlchemy, nem Rich, nem framework web, nem `os`.
- `service_layer` depende de `domain` e de abstrações (protocolos).
- `adapters` dependem de `domain` e implementam as abstrações.
- `entrypoints` dependem da camada de serviço.

Se um dia for preciso importar `sqlalchemy` dentro de `domain/`, a resposta é não — o dado entra por repositório.

| Caso de uso | Parâmetros | Descrição |
|---|---|---|
| `CalcularResultado` | código | Calcula e persiste escores |
| `ExportarColeta` | coleta, formato | Gera CSV/JSON |
| `ExcluirPorRetirada` | código | Exclui e audita |

O handler orquestra; a regra fica no domínio. Handler com `if` de cálculo é sinal de que a regra vazou.

## Como o participante responde

A primeira decisão não é técnica, é metodológica: **como o participante responde**.

| Modelo | Como funciona | Vantagens | Custos |
|---|---|---|---|
| **A — Aplicação assistida** | Pesquisador entrega um dispositivo; a ferramenta roda localmente | Sem exposição na internet; controle total do ambiente; menor risco de segurança | Exige presença física; logística de dispositivo |
| **B — Aplicação remota** | Participante recebe link/código de uso único e responde de onde estiver | Alcance; conveniência; aderência | Superfície de exposição; necessidade de hospedagem segura; controle de ambiente menor |

A escolha deve ser feita com o pesquisador e registrada no método. A recomendação inicial é o **modelo A** para a primeira coleta: reduz risco jurídico e de segurança, e a literatura sobre equivalência digital/papel não exige aplicação remota.

## Topologia de execução

A aplicação roda em **Docker Compose**. O **Postgres é externo ao compose** — já existe e é compartilhado, e a aplicação se conecta a ele pela rede.

O banco de itens **não** fica no Postgres compartilhado: é um arquivo licenciado, montado como volume somente-leitura no contêiner da aplicação. Isso mantém os itens fora do banco e fora do controle de versão.

## Como a aplicação alcança o Postgres

Três formas, em ordem de preferência:

1. **Rede Docker compartilhada** — o Postgres também é um contêiner. Criar uma rede externa, anexar os dois, conectar pelo **nome do serviço**.
2. **`host.docker.internal`** — o Postgres roda na mesma máquina, fora do Docker.
3. **IP fixo + TLS** — o Postgres está em outra máquina. IP fixo + TLS com verificação de certificado (`sslmode=verify-full`).

Preferir nome de serviço ou `host.docker.internal` a IP: endereço IP muda, nome não. E, se o Postgres estiver em outra máquina, o tráfego carrega dados de saúde — TLS deixa de ser recomendação e passa a ser requisito.

> **macOS:** contêineres não alcançam o `localhost` do host. Para um Postgres rodando fora do Docker na mesma máquina, use `host.docker.internal` — `127.0.0.1` aponta para o próprio contêiner e a conexão falha.

## Requisitos de segurança da conexão

| Requisito | Motivo |
|---|---|
| TLS com verificação de certificado (`sslmode=verify-full`) quando o banco não está no mesmo host | Dados de saúde em trânsito |
| Postgres sem exposição pública — nunca com `5432` aberto para a internet | Superfície de ataque |
| Credenciais fora do compose e do repositório, via `.env` ignorado ou *secrets* | Vazamento acidental |
| Usuário de banco com privilégio mínimo, restrito ao schema da aplicação | Contenção de dano |
| Volume do Postgres em disco criptografado (FileVault ou equivalente) | Criptografia em repouso |
| Backup por `pg_dump` criptografado, com teste de restauração | Perda de dados |

O detalhamento está na seção de Conformidade.

## Decisões estruturais

1. **O banco de itens é dado, não código.** Carregado de arquivo licenciado, com identificador de versão. Trocar de instrumento não exige alterar o motor.
2. **As regras de escore são declarativas.** Cada regra declara fórmula, fonte e versão. O motor executa regras; não as contém hardcoded.
3. **Anonimização na origem.** Não existe campo de nome no modelo de dados. Se não existe, não vaza.

## Stack e padrão de código

| Peça | Escolha | Papel |
|---|---|---|
| Linguagem | **Python 3.12+** | Implementação |
| Arquitetura | **Cosmic Python** (*Architecture Patterns with Python*, Percival & Gregory, 2020) | Domínio puro, service layer, repository e unit of work |
| Terminal | **Rich** | Apresentação da CLI do pesquisador — não é a interface do participante |
| Lint e formatação | **ruff** | `select = [E, F, I, UP, B, SIM, C4, PT, RUF]`, linha de 100 |
| Testes | **pytest** | Marcadores `unit`, `integration`, `e2e`; integração contra Postgres real, nunca SQLite |
| Execução | **Docker Compose** | Aplicação em contêiner; Postgres externo ao compose |
| Banco | **PostgreSQL** | Já existente, acessado por conexão de rede |

A regra de dependência é a de sempre: `domain` não importa SQLAlchemy, Rich, framework web nem `os`; `service_layer` depende de `domain` e de protocolos; `adapters` implementam os protocolos; `entrypoints` chamam a camada de serviço. Se a fórmula de escore estiver no SQL, no controller ou no template, ela deixa de ser auditável — e é justamente a auditabilidade que dá valor ao projeto.

O framework web ainda não está decidido, e isso não bloqueia nada: o domínio não depende dele.
