# SPECS — Especificação técnica do schema-check

Este documento reúne a **parte técnica do projeto**: escopo do sistema, requisitos, infraestrutura e etapas de implementação. A arquitetura em camadas está em [`ARCHITECTURE.md`](ARCHITECTURE.md) e a segurança da operação em [`SECURITY.md`](SECURITY.md).

A **fundamentação científica**, o **estudo**, a **pesquisa**, as **referências** e o **glossário** estão na pasta [`./docs/`](docs/). Esta separação é deliberada: quem quer entender a pesquisa lê o site em `docs/`; quem quer saber como o sistema será construído lê o SPECS.

> **Status:** fase 0 — documentação. Ainda não existe código de aplicação, banco de itens nem motor de escore. Este repositório contém apenas o estudo que fundamenta o projeto.

---

## 1. Escopo do sistema

### 1.1 O que a ferramenta faz

- Cadastra uma coleta com número de CAAE e versão do TCLE.
- Apresenta o TCLE e registra o consentimento (versão + data/hora).
- Gera código de participante e aplica o instrumento.
- Valida completude e registra itens em branco explicitamente.
- Calcula escore bruto, médio e contagem de itens extremos por esquema.
- Calcula escores por domínio.
- Calcula os dois indicadores de forma independente.
- Guarda a memória de cálculo de cada escore.
- Registra versão do instrumento, versão do algoritmo, modo de administração e data/hora.
- Exporta a tabela de escores em CSV e JSON, com dicionário de dados.
- Registra retirada de consentimento e executa exclusão auditável.
- Opera em modo demonstração, sem gravar dados, antes da aprovação do CEP.

### 1.2 O que a ferramenta não faz

- Não emite diagnóstico, laudo ou parecer.
- Não produz documento clínico. A saída é uma tabela de escores.
- Não interpreta resultados por conta própria — não gera texto conclusivo.
- Não usa IA para interpretar respostas.
- Não coleta nome, e-mail, CPF, telefone ou IP.
- Não envia dados para serviços de terceiros.
- Não permite edição silenciosa de registros já submetidos.
- Não publica nem distribui os itens do instrumento.
- Não inventa normas populacionais que não existem.

### 1.3 Configuração por coleta

O instrumento não é fixo no código. A sessão é montada a partir de uma configuração, e essa configuração pertence à **coleta**, não ao paciente.

| Nível | O que se define | Varia por participante? |
|---|---|---|
| **Coleta / braço** | Protocolos, versões, ordem, modelo de domínios, tempos | Não — igual para todos do braço |
| **Sessão** | Apenas o que a coleta define | — |
| **Participante** | Acessibilidade, pausa, retomada | Sim, sem alterar conteúdo |

**Por que não por paciente.** Em pesquisa, todos os participantes do mesmo braço respondem ao mesmo instrumento, na mesma versão, com as mesmas instruções e na mesma ordem. Mudar o questionário por paciente quebra a comparabilidade, conflita com o protocolo aprovado no CEP e não se sustenta no método. Se o desenho exige grupos diferentes, isso é **braço de pesquisa** — declarado no protocolo e aprovado —, não um ajuste individual.

A configuração carrega:

- **Protocolo:** YSQ-S3, triagem Lifetraps ou testes de capítulo (um por armadilha).
- **Versão** do instrumento e do banco de itens.
- **Ordem** de aplicação — o contrabalanceamento é feito por braço, não por sorteio na hora.
- **Modelo de domínios** (5 ou 4), quando há YSQ; proibido quando só há Lifetraps.
- **Tempos** de resposta — a triagem exige infância e agora; YSQ e testes de capítulo têm tempo único.

A sessão apresenta **apenas** os blocos previstos. Item fora da configuração não aparece; protocolo não habilitado não roda; e a configuração aplicada é gravada nos metadados de cada sessão.

> **Custo de resposta:** YSQ-S3 (90 itens) + triagem (22 afirmações × 2 tempos = 44 respostas) = 134 respostas. Com testes de capítulo, some 10 por armadilha. Isso entra no TCLE e no método.

---

## 2. Requisitos

### 2.1 Funcionais

| ID | Requisito |
|---|---|
| RF-01 | Configurar coleta com CAAE, versão do TCLE e versão do instrumento |
| RF-02 | Apresentar TCLE e registrar consentimento com versão e timestamp |
| RF-03 | Gerar código de participante sem dado identificável |
| RF-04 | Aplicar os 90 itens com progresso e retomada |
| RF-05 | Registrar item em branco explicitamente, sem imputação silenciosa |
| RF-06 | Calcular `S_s`, `M_s`, `C_s` e `D_d` conforme o modelo de pontuação |
| RF-07 | Exibir e exportar os dois indicadores calculados separadamente |
| RF-08 | Manter memória de cálculo acessível por escore |
| RF-09 | Gravar versão do instrumento e do algoritmo em cada registro |
| RF-10 | Exportar CSV e JSON com dicionário de dados |
| RF-11 | Registrar retirada de consentimento e excluir dados do código, com auditoria |
| RF-12 | Operar em modo demonstração sem persistência |
| RF-13 | Emitir quantitativo de coletas para o relatório ao CEP |
| RF-14 | Permitir escolher o modelo de domínios (5 ou 4) por coleta, gravando modelo, versão e regra de agregação |
| RF-15 | Montar a sessão a partir da configuração da coleta, sem instrumento fixo no código |
| RF-16 | Gravar a configuração aplicada (protocolos, versões, ordem, modelo) em cada sessão |
| RF-17 | Registrar o braço de contrabalanceamento em cada sessão |
| RF-18 | Exportar escores de YSQ e de Lifetraps em grupos separados, sem índice combinado |

### 2.2 Não funcionais

| ID | Requisito |
|---|---|
| RNF-01 | Determinismo nos cálculos, com aritmética decimal e arredondamento documentado |
| RNF-02 | Nenhum item licenciado no repositório, em logs ou em exports de código |
| RNF-03 | Criptografia em trânsito e em repouso |
| RNF-04 | Ausência total de telemetria e de chamadas a terceiros |
| RNF-05 | Trilha de auditoria imutável para criação, alteração e exclusão |
| RNF-06 | Acessibilidade (WCAG 2.1 AA) e uso em celular |
| RNF-07 | Backup criptografado com teste de restauração documentado |

---

## 3. Arquitetura

### 3.1 Camadas e regra de dependência

```
entrypoints/        CLI (Rich), web (NiceGUI)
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

### 3.2 Como o participante responde

A primeira decisão não é técnica, é metodológica: **como o participante responde**.

| Modelo | Como funciona | Vantagens | Custos |
|---|---|---|---|
| **A — Aplicação assistida** | Pesquisador entrega um dispositivo; a ferramenta roda localmente | Sem exposição na internet; controle total do ambiente; menor risco de segurança | Exige presença física; logística de dispositivo |
| **B — Aplicação remota** | Participante recebe link/código de uso único e responde de onde estiver | Alcance; conveniência; aderência | Superfície de exposição; necessidade de hospedagem segura; controle de ambiente menor |

A escolha deve ser feita com o pesquisador e registrada no método. A recomendação inicial é o **modelo A** para a primeira coleta: reduz risco jurídico e de segurança, e a literatura sobre equivalência digital/papel não exige aplicação remota.

### 3.3 Topologia de execução

A aplicação roda em **Docker Compose**. O **Postgres é externo ao compose** — já existe e é compartilhado, e a aplicação se conecta a ele pela rede.

O banco de itens **não** fica no Postgres compartilhado: é um arquivo licenciado, montado como volume somente-leitura no contêiner da aplicação. Isso mantém os itens fora do banco e fora do controle de versão.

### 3.4 Como a aplicação alcança o Postgres

Três formas, em ordem de preferência:

1. **Rede Docker compartilhada** — o Postgres também é um contêiner. Criar uma rede externa, anexar os dois, conectar pelo **nome do serviço**.
2. **`host.docker.internal`** — o Postgres roda na mesma máquina, fora do Docker.
3. **IP fixo + TLS** — o Postgres está em outra máquina. IP fixo + TLS com verificação de certificado (`sslmode=verify-full`).

Preferir nome de serviço ou `host.docker.internal` a IP: endereço IP muda, nome não. E, se o Postgres estiver em outra máquina, o tráfego carrega dados de saúde — TLS deixa de ser recomendação e passa a ser requisito.

> **macOS:** contêineres não alcançam o `localhost` do host. Para um Postgres rodando fora do Docker na mesma máquina, use `host.docker.internal` — `127.0.0.1` aponta para o próprio contêiner e a conexão falha.

### 3.5 Requisitos de segurança da conexão

| Requisito | Motivo |
|---|---|
| TLS com verificação de certificado (`sslmode=verify-full`) quando o banco não está no mesmo host | Dados de saúde em trânsito |
| Postgres sem exposição pública — nunca com `5432` aberto para a internet | Superfície de ataque |
| Credenciais fora do compose e do repositório, via `.env` ignorado ou *secrets* | Vazamento acidental |
| Usuário de banco com privilégio mínimo, restrito ao schema da aplicação | Contenção de dano |
| Volume do Postgres em disco criptografado (FileVault ou equivalente) | Criptografia em repouso |
| Backup por `pg_dump` criptografado, com teste de restauração | Perda de dados |

O detalhamento está em [`SECURITY.md`](SECURITY.md).

### 3.6 Decisões estruturais

1. **O banco de itens é dado, não código.** Carregado de arquivo licenciado, com identificador de versão. Trocar de instrumento não exige alterar o motor.
2. **As regras de escore são declarativas.** Cada regra declara fórmula, fonte e versão. O motor executa regras; não as contém hardcoded.
3. **Anonimização na origem.** Não existe campo de nome no modelo de dados. Se não existe, não vaza.

### 3.7 Stack e padrão de código

| Peça | Escolha | Papel |
|---|---|---|
| Linguagem | **Python 3.12+** (imagem Docker em 3.14) | Implementação |
| Arquitetura | **Cosmic Python** (*Architecture Patterns with Python*, Percival & Gregory, 2020) | Domínio puro, service layer, repository e unit of work |
| Interface web | **NiceGUI** | Documentação gerada pelo MkDocs e formulário do participante |
| Terminal | **Rich** | Apresentação da CLI do pesquisador — não é a interface do participante |
| Lint e formatação | **ruff** | `select = [E, F, I, UP, B, SIM, C4, PT, RUF]`, linha de 100 |
| Testes | **pytest** | Marcadores `unit`, `integration`, `e2e`; integração contra PostgreSQL real, nunca SQLite |
| Execução | **Docker Compose** | Aplicação em contêiner; PostgreSQL externo ao compose |
| Banco | **PostgreSQL** | Já existente, acessado por conexão de rede |

A regra de dependência é a de sempre: `domain` não importa SQLAlchemy, NiceGUI, Rich nem `os`; `service_layer` depende de `domain` e de protocolos; `adapters` implementam os protocolos; `entrypoints` chamam a camada de serviço. Se a fórmula de escore estiver no SQL, no controller ou no template, ela deixa de ser auditável — e é justamente a auditabilidade que dá valor ao projeto.

O detalhamento das camadas, do domínio e da estratégia de testes está em [`ARCHITECTURE.md`](ARCHITECTURE.md).

---

## 4. Infraestrutura e execução

A aplicação roda em **Docker Compose**. O **PostgreSQL é externo ao compose** — já existe e é compartilhado, e a aplicação se conecta a ele pela rede. A porta local é **47123**.

### 4.1 Imagem

O `Dockerfile` constrói a imagem em dois estágios:

1. **docs:** o MkDocs Material gera o site estático a partir de `docs/`, com `--strict`.
2. **app:** o NiceGUI serve esse site em `/docs`, redireciona a home (`/`) para ele e expõe a interface web do pesquisador.

```mermaid
flowchart TD
    Docs["docs/<br/>estudo · pesquisa · glossário · regras"] --> MkDocs["mkdocs build --strict"]
    MkDocs --> Site["site/<br/>HTML estático"]
    Site --> App["NiceGUI<br/>porta 47123"]
    App --> Browser[("Navegador<br/>localhost ou IP da máquina")]
```

### 4.2 Acesso pela rede local

O NiceGUI escuta em `0.0.0.0` (`SCHEMA_CHECK_HOST`) e o Compose publica a porta sem IP fixo (`"47123:47123"`), o que alcança todas as interfaces da máquina. O site responde em `http://localhost:47123` e em `http://<ip-da-máquina>:47123`. Se outra máquina não acessa:

1. `curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:47123/` no servidor deve devolver `200`;
2. `docker ps` deve mostrar `0.0.0.0:47123->47123/tcp`;
3. o firewall do servidor precisa liberar a porta (`sudo ufw allow 47123/tcp`);
4. Docker via snap não publica a porta para fora da máquina;
5. proxy automático no cliente (WPAD/PAC) manda o endereço da rede local para um proxy;
6. servidor com duas interfaces na mesma sub-rede (cabo e Wi-Fi) gera ARP flux — deixar uma só, ou `arp_ignore=1` e `arp_announce=2`.

O `mkdocs.yml` não define `site_url`: o site usa caminhos relativos e funciona por qualquer host ou IP.

### 4.3 Como a aplicação alcança o PostgreSQL

```mermaid
flowchart TD
    A{"O PostgreSQL roda em contêiner?"}
    A -- "Sim" --> B["Rede Docker compartilhada<br/>conectar pelo nome do serviço"]
    A -- "Não" --> C{"Está na mesma máquina?"}
    C -- "Sim" --> D["host.docker.internal<br/>não use 127.0.0.1"]
    C -- "Não" --> E["IP fixo + TLS<br/>sslmode=verify-full"]
```

Preferir nome de serviço ou `host.docker.internal` a IP: endereço IP muda, nome não. E, se o PostgreSQL estiver em outra máquina, o tráfego carrega dados de saúde — TLS deixa de ser recomendação e passa a ser requisito.

> **macOS:** contêineres não alcançam o `localhost` do host. Para um PostgreSQL rodando fora do Docker na mesma máquina, use `host.docker.internal` — `127.0.0.1` aponta para o próprio contêiner e a conexão falha.

O detalhamento de credenciais, criptografia, backup, auditoria e resposta a incidente está em [`SECURITY.md`](SECURITY.md).

### 4.4 Comandos

| Comando | O que faz |
|---|---|
| `make build` | Constrói a imagem Docker da aplicação |
| `make dist` | Gera o site estático do MkDocs em `site/` |
| `make start` | Sobe a aplicação em Docker, mostra o endereço na rede local e exibe os logs |
| `make stop` | Para os contêineres da aplicação |
| `make remove` | Remove os contêineres da aplicação |
| `make logs` | Exibe apenas os logs da aplicação |
| `make test` | Roda os testes unitários |
| `make lint` | Roda o ruff |
| `make format` | Formata o código Python com ruff |

---

## 5. Etapas do projeto

| Etapa | Entrega | Estado |
|---|---|---|
| **0 — Fundação** | Site de documentação do estudo, referências, SPECS, ARCHITECTURE e SECURITY | Em andamento |
| **1 — Regras de negócio** | Fórmulas, casos-limite, dados ausentes, matriz de rastreabilidade | Próxima |
| **2 — Alinhamento com o protocolo** | Instrumento, TCLE e versões conferidos contra o projeto aprovado no CEP | Planejada |
| **3 — Modelo de dados** | Esquema de dados, versionamento de instrumento e de resultado | Planejada |
| **4 — Motor de escore** | Cálculo com testes sobre dados sintéticos | Planejada |
| **5 — Fluxo de coleta** | TCLE, código de participante, aplicação, exportação | Planejada |
| **6 — Piloto** | Aplicação com dados sintéticos e revisão do pesquisador | Planejada |
| **7 — Coleta** | Uso real, somente após parecer favorável do CEP | Planejada |

A ordem importa: cada etapa só começa quando a anterior está documentada. O valor do projeto está na explicitude, não na velocidade.
