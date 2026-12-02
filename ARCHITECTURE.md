# ARCHITECTURE — Arquitetura do schema-check

Decisões de arquitetura e de stack do schema-check. O escopo, os requisitos, a
infraestrutura e as etapas estão em [`SPECS.md`](SPECS.md); a segurança da
operação está em [`SECURITY.md`](SECURITY.md).

**Stack:** Python 3.12+ (imagem Docker em 3.14), NiceGUI, Rich, ruff, pytest,
Docker Compose, PostgreSQL externo ao compose.
**Padrão:** *Architecture Patterns with Python* (Percival & Gregory, 2020) — o
"Cosmic Python".

---

## 1. Por que Cosmic Python

O projeto tem uma característica que domina todas as outras: **as regras de
cálculo são o produto**. Se a fórmula de escore estiver espalhada entre
controller, SQL e template, ela deixa de ser auditável — e um resultado que não
se consegue auditar não serve para uma dissertação.

Cosmic Python resolve isso separando o modelo de domínio da infraestrutura. O
ganho concreto aqui:

| Ganho | Efeito no projeto |
|---|---|
| Domínio puro, sem framework | As fórmulas são testáveis sem banco, sem rede, sem Docker |
| Repository + Unit of Work | Trocar PostgreSQL por outro armazenamento não toca na regra |
| Service layer explícita | Cada caso de uso tem nome, entrada e saída |
| Inversão de dependência | O domínio não importa SQLAlchemy, NiceGUI, Rich nem framework web |
| Testes rápidos | Milhares de asserções de escore em segundos |

---

## 2. Camadas e regra de dependência

```mermaid
flowchart TD
    E["entrypoints<br/>CLI (Rich) · web (NiceGUI)"] --> S["service_layer<br/>casos de uso · comandos · UoW"]
    S --> D["domain<br/>entidades · VOs · regras · escores"]
    A["adapters<br/>ORM · repositórios · exportação"] --> D
    A -. "implementam os protocolos" .-> S
```

A seta de dependência aponta **sempre para dentro**:

- `domain` não importa nada de fora. Nem SQLAlchemy, nem Rich, nem NiceGUI, nem
  `os`.
- `service_layer` depende de `domain` e de abstrações (protocolos).
- `adapters` dependem de `domain` e implementam as abstrações.
- `entrypoints` dependem de `service_layer`.

Se um dia for preciso importar `sqlalchemy` dentro de `domain/`, a resposta é
não — o dado entra por repositório.

---

## 3. Mapa do domínio

### 3.1 Value objects

Objetos imutáveis, comparados por valor, que carregam validação.

| VO | Invariante |
|---|---|
| `CodigoParticipante` | Formato `P` + dígitos; nunca vazio; nunca dado pessoal |
| `VersaoInstrumento` | Identificador estável + hash do conteúdo |
| `VersaoAlgoritmo` | Identificador estável da regra de cálculo |
| `Resposta` | Inteiro de 1 a 6, ou ausente explícito |
| `Consentimento` | Versão do TCLE + timestamp; imutável após registro |
| `EscoreEsquema` | Soma, média e contagem de extremos, consistentes entre si |
| `FaixaEscore` | Intervalo fechado; não sobrepõe outra faixa |

### 3.2 Entidades e agregados

| Agregado | Raiz | Contém |
|---|---|---|
| **Instrumento** | `Instrumento` | `Item`s, escala, versão. Somente leitura em runtime. |
| **Aplicacao** | `Aplicacao` | Código do participante, consentimento, respostas, estado |
| **Resultado** | `Resultado` | Escores por esquema e domínio, versões, timestamp |

`Aplicacao` é o agregado que protege as invariantes de coleta:

- não existe resposta sem consentimento registrado;
- não existem duas respostas para o mesmo item;
- não se altera resposta depois de submetida — corrige-se com novo registro;
- não se calcula resultado de aplicação incompleta sem marcar o que faltou.

```mermaid
classDiagram
    class Instrumento {
        +VersaoInstrumento versao
        +list~Item~ itens
    }
    class Aplicacao {
        +CodigoParticipante codigo
        +Consentimento consentimento
        +list~Resposta~ respostas
    }
    class Resultado {
        +list~EscoreEsquema~ escores
        +VersaoAlgoritmo versao
    }

    Instrumento --> Aplicacao : aplicado em
    Aplicacao --> Resultado : origina
```

```mermaid
stateDiagram-v2
    [*] --> Criada
    Criada --> Consentida: TCLE aceito
    Consentida --> EmAplicacao: primeiro item
    EmAplicacao --> Submetida: respostas enviadas
    EmAplicacao --> Interrompida: participante encerra
    Submetida --> Calculada: escore gerado
    Calculada --> [*]
    Interrompida --> [*]
    Submetida --> Excluida: retirada de consentimento
    Calculada --> Excluida: retirada de consentimento
    Excluida --> [*]
```

### 3.3 Serviços de domínio

Funções puras, sem estado, que não pertencem a uma entidade específica:

```python
def calcular_escore_esquema(respostas: Sequence[Resposta]) -> EscoreEsquema: ...
def calcular_escore_dominio(escores: Sequence[EscoreEsquema]) -> EscoreDominio: ...
def aplicar_criterios(escore: EscoreEsquema) -> Indicadores: ...
```

São o coração auditável do projeto. Cada uma tem uma referência na documentação
de regras de negócio.

### 3.4 Modelos de domínio

O agrupamento dos 18 esquemas não é constante no código: é **configuração**, com
dois modelos e regras de agregação distintas.

| Modelo | Domínios | Agregação | Fonte |
|---|---|---|---|
| `5-dominios` (padrão) | 5 | `SOMA` | Young, Klosko & Weishaar (2003) |
| `4-dominios` | 4 | `MEDIA_DAS_SUBESCALAS` | Bach, Lockwood & Young (2018), Tabela 2 |

`domain/dominios.py` valida na importação que cada modelo cobre os 18 esquemas
exatamente uma vez e que a quantidade de domínios é a esperada. `obter_modelo()`
aceita o identificador como texto e falha com mensagem explícita para modelo
desconhecido.

O modelo escolhido entra no `Resultado` e na exportação. Sem esse registro o
escore de domínio não é reproduzível — e escores calculados em modelos
diferentes não são comparáveis.

### 3.5 Configuração de sessão e montagem

`domain/protocolos.py` define `Protocolo`, `Armadilha`, `Tempo`,
`ProtocoloConfig` e `ConfiguracaoSessao`. `domain/sessao.py` define `Item`,
`Bloco`, `BancoDeItens` e `planejar_sessao()`.

| Regra | Onde é garantida |
|---|---|
| Protocolo repetido na sessão | `ConfiguracaoSessao` |
| YSQ exige modelo de domínios; Lifetraps o proíbe | `ConfiguracaoSessao` |
| Triagem exige infância + agora | `ProtocoloConfig` |
| Teste de capítulo exige ao menos uma armadilha | `ProtocoloConfig` |
| Item de outro protocolo ou de outra armadilha | `planejar_sessao` |
| Ordem dos blocos = ordem da configuração | `planejar_sessao` |
| Braços com conteúdo idêntico, só a ordem muda | `ConfiguracaoEstudo` |

`domain/estudo.py` fecha o desenho da coleta: `ConfiguracaoEstudo` recebe os
dois protocolos e o modelo de domínios, e `sessao(braco)` devolve a sessão na
ordem do braço. Os dois braços têm conteúdo idêntico; só a ordem muda —
invariante coberta por teste.

```mermaid
sequenceDiagram
    participant CLI
    participant Sessao as planejar_sessao
    participant Banco as BancoDeItens

    CLI->>Sessao: configuração + banco
    loop cada protocolo
        Sessao->>Banco: listar(protocolo, versão, armadilha)
        Banco-->>Sessao: itens licenciados
        Sessao->>Sessao: validar protocolo, armadilha e duplicidade
    end
    Sessao-->>CLI: blocos na ordem configurada
```

O planejador não conhece o texto dos itens: recebe um `BancoDeItens` e pede por
`(protocolo, versão, armadilha)`. O adaptador do arquivo licenciado implementa
esse protocolo; os testes usam um banco sintético, sem nenhum item real.

A configuração pertence à **coleta**, não ao participante. O que varia por
participante é o braço e ajustes de acessibilidade. Ver
[`SPECS.md` §1.3](SPECS.md#13-configuração-por-coleta).

---

## 4. Repositórios e Unit of Work

### 4.1 Abstrações

```python
class InstrumentoRepository(Protocol):
    def obter(self, versao: VersaoInstrumento) -> Instrumento: ...


class AplicacaoRepository(Protocol):
    def adicionar(self, aplicacao: Aplicacao) -> None: ...
    def obter(self, codigo: CodigoParticipante) -> Aplicacao: ...


class ResultadoRepository(Protocol):
    def adicionar(self, resultado: Resultado) -> None: ...
    def listar(self, coleta_id: UUID) -> list[Resultado]: ...


class AuditoriaRepository(Protocol):
    def registrar(self, evento: EventoAuditoria) -> None: ...
```

Regra: **repositório devolve objeto de domínio, nunca objeto ORM**. Se o `Row`
do SQLAlchemy vaza para o serviço, a separação morreu.

### 4.2 Unit of Work

Uma transação por caso de uso. Consentimento, respostas, resultado e auditoria
entram juntos ou não entram.

```python
with uow:
    uow.aplicacoes.adicionar(aplicacao)
    uow.auditoria.registrar(evento)
    uow.commit()
```

O `commit` é o único ponto que fala com o banco. Exceção no meio → rollback →
nada persistido.

---

## 5. Camada de serviço

Casos de uso, um por operação de negócio. Recebem comando, devolvem resultado.
Sem HTTP, sem SQL, sem Rich.

| Caso de uso | Entrada | Efeito |
|---|---|---|
| `IniciarColeta` | CAAE, versão do TCLE | Cria coleta |
| `RegistrarConsentimento` | código, versão do TCLE | Registra consentimento |
| `RegistrarRespostas` | código, respostas | Valida e persiste |
| `CalcularResultado` | código | Calcula e persiste escores |
| `ExportarColeta` | coleta, formato | Gera CSV/JSON |
| `ExcluirPorRetirada` | código | Exclui e audita |

Formato dos handlers:

```python
def calcular_resultado(
    cmd: CalcularResultado,
    uow: AbstractUnitOfWork,
) -> Resultado:
    with uow:
        aplicacao = uow.aplicacoes.obter(cmd.codigo)
        resultado = dominio.calcular(aplicacao)
        uow.resultados.adicionar(resultado)
        uow.commit()
    return resultado
```

O handler orquestra; a regra fica no domínio. Handler com `if` de cálculo é
sinal de que a regra vazou.

```mermaid
sequenceDiagram
    participant CLI
    participant Handler
    participant UoW
    participant Repo as Repositório
    participant DB as PostgreSQL

    CLI->>Handler: CalcularResultado(código)
    Handler->>UoW: begin
    Handler->>Repo: obter(código)
    Repo->>DB: SELECT
    DB-->>Repo: respostas
    Repo-->>Handler: Aplicacao
    Handler->>Handler: domínio calcula
    Handler->>Repo: adicionar(resultado)
    Handler->>UoW: commit
    UoW->>DB: COMMIT
    Handler-->>CLI: Resultado
```

---

## 6. Interface web e documentação

O framework web é o **NiceGUI**. Ele tem dois papéis:

1. **Servir a documentação** gerada pelo MkDocs. O `Dockerfile` gera o site
   estático a partir de `docs/` no estágio `docs`; o estágio `app` copia esse
   site para `./site/` e o NiceGUI o publica em `/docs` via
   `app.add_static_files`. A home (`/`) redireciona para `/docs/index.html`.
2. **Ser a interface do participante** — formulário de coleta, quando a etapa 5
   do projeto for implementada.

Regras:

- A camada web é fina: formata, valida o que é de interface e delega à camada
  de serviço. Fórmula de escore não mora aqui.
- O NiceGUI não importa `domain` diretamente para calcular nada; chama casos de
  uso.
- Nada de telemetria, CDN, analytics ou fonte externa. Todos os recursos são
  servidos pela própria aplicação (RNF-04).

```mermaid
flowchart TD
    Browser[("Navegador<br/>localhost ou IP da máquina")] --> Web["NiceGUI<br/>entrypoints/web"]
    Web --> Docs["/docs<br/>site estático do MkDocs"]
    Web --> SL["service_layer<br/>casos de uso"]
    SL --> Domain["domain<br/>regras e escores"]
```

---

## 7. CLI e Rich

Rich é biblioteca de **terminal**. O projeto é uma aplicação web, e a CLI é a
ferramenta do pesquisador. A decisão é explícita:

> **Rich é a camada de apresentação da CLI do pesquisador. Não é a interface do
> participante.**

Papéis concretos:

| Uso | Exemplo |
|---|---|
| Tabela de escores no terminal | `schema-check escores --coleta 2026-01` |
| Progresso de carga do banco de itens | barra de progresso na validação do instrumento |
| Diagnóstico de conexão | painel com versão do PostgreSQL, latência, `sslmode` em uso |
| Exportação | resumo do que foi exportado, contagens, caminho do arquivo |
| Modo demonstração | execução com dados sintéticos, sem persistência |

Regras:

- Rich **nunca** é importado em `domain/` nem em `service_layer/`.
- A CLI é fina: formata e chama casos de uso.
- Toda saída testável: `Console(file=StringIO())`, para que os testes não
  dependam do terminal.

---

## 8. Estrutura de diretórios

Estado atual e alvos planejados (marcados como *planejado*):

```
src/schema_check/
├─ domain/
│  ├─ esquemas.py           # os 18 EIDs, com identificadores estáveis
│  ├─ dominios.py           # modelos de 5 e 4 domínios + agregação
│  ├─ protocolos.py         # YSQ/Lifetraps, tempos, configuração da sessão
│  ├─ estudo.py             # dois instrumentos, braços contrabalanceados
│  ├─ sessao.py             # montagem dos blocos a partir da configuração
│  ├─ instrumento.py        # planejado: Instrumento, Item, escala
│  ├─ aplicacao.py          # planejado: Aplicacao, Resposta, Consentimento
│  ├─ escores.py            # planejado: funções puras de cálculo
│  ├─ valores.py            # planejado: VOs
│  └─ erros.py              # planejado
├─ service_layer/           # planejado: comandos, handlers, unit_of_work
├─ adapters/                # planejado: ORM, repositórios, exportação
├─ entrypoints/
│  ├─ cli.py                # Rich (CLI do pesquisador)
│  └─ web/                  # NiceGUI (interface web do pesquisador)
└─ config.py                # planejado

tests/
├─ unit/                    # domínio, CLI e handlers, sem I/O
├─ integration/             # planejado: repositórios contra PostgreSQL real
├─ e2e/                     # planejado: CLI e fluxo completo
└─ conftest.py
```

A raiz do repositório guarda a documentação técnica:

| Arquivo | Conteúdo |
|---|---|
| `SPECS.md` | Escopo, requisitos, infraestrutura e etapas |
| `ARCHITECTURE.md` | Este documento: camadas, domínio, testes, qualidade |
| `SECURITY.md` | Conexão, credenciais, criptografia, backup, auditoria e incidentes |
| `README.md` | Mecânica: Docker, Makefile, como gerar o site |

A pasta `docs/` contém **somente** a documentação do propósito do projeto
(estudo, pesquisa, glossário e regras de negócio), publicada pelo MkDocs.

---

## 9. Estratégia de testes

Três camadas, com fronteiras claras. O objetivo é que a maior parte dos testes
rode sem banco.

### 9.1 Unitários — domínio

Sem I/O, sem mock, sem fixture de banco. Testam as fórmulas e as invariantes de
configuração.

```python
def test_media_de_cinco_itens():
    respostas = [Resposta(i, v) for i, v in enumerate([6, 6, 5, 4, 1], start=1)]
    escore = calcular_escore_esquema(respostas)
    assert escore.soma == 22
    assert escore.media == 4.4
    assert escore.extremos == 3
```

Invariantes que merecem teste explícito:

- soma sempre entre `5 × 1` e `5 × 6`;
- média sempre entre 1 e 6;
- contagem de extremos nunca maior que o número de itens;
- ausência de item não vira zero;
- item duplicado é rejeitado;
- resultado é determinístico e não depende da ordem de entrada;
- os dois braços do estudo têm conteúdo idêntico e apenas a ordem muda.

### 9.2 Unitários — handlers

Handlers testados com um `FakeUnitOfWork` em memória. Sem PostgreSQL, sem
Docker.

### 9.3 Integração — repositórios

Contra um **PostgreSQL real**, nunca SQLite: o projeto usa PostgreSQL, e
comportamento de tipo, transação e constraint difere. `testcontainers` sobe o
banco no teste.

O que cobrir:

- round-trip de agregado (salvar → ler → igual);
- rollback de UoW em exceção;
- constraint de unicidade (duas respostas para o mesmo item);
- migração aplicada do zero.

### 9.4 E2E — CLI

Exercitam o caminho completo com dados sintéticos. Rich com
`Console(file=StringIO())`.

### 9.5 Marcação

```bash
pytest -m unit          # rápido, sem Docker
pytest -m integration   # exige PostgreSQL
pytest -m e2e
```

`pytest -m "not integration"` deve rodar em qualquer máquina, sem
infraestrutura.

---

## 10. Qualidade de código

| Ferramenta | Papel | Configuração |
|---|---|---|
| **ruff** (lint) | Estilo, imports, bugs comuns | `pyproject.toml`, `select = [E, F, I, UP, B, SIM, C4, PT, RUF]` |
| **ruff** (format) | Formatação | `line-length = 100`, aspas duplas |
| **pytest** | Testes | `--strict-markers`, marcadores `unit`/`integration`/`e2e` |
| **coverage** | Cobertura | `branch = true` |

Comandos de referência:

```bash
uv run ruff check .
uv run ruff format --check .
uv run pytest -m "not integration"
```

Cobertura é indicador, não meta. Um domínio com 100% de linha e zero teste de
invariante é pior que 80% com invariantes cobertas.

---

## 11. Anti-padrões a evitar

| Anti-padrão | Por que é problema aqui |
|---|---|
| Fórmula de escore no SQL ou no template | Deixa de ser auditável e testável |
| Domínio importando SQLAlchemy ou NiceGUI | Acopla a regra ao framework; mata o teste rápido |
| Repositório devolvendo objeto ORM | Vaza infraestrutura para o serviço |
| Regra de negócio no controller/CLI | Duplica a regra em cada entrada |
| Domínio anêmico com tudo no serviço | A regra perde o lugar natural |
| Mock de repositório em teste de domínio | Testa o mock, não a regra |
| SQLite no teste de integração | Esconde diferenças reais do PostgreSQL |
| Recurso de interface vindo de CDN | Contraria o RNF-04 e expõe o participante |

---

## 12. Decisões pendentes

| Decisão | Impacto | Observação |
|---|---|---|
| Ferramenta de migração | Schema do banco | Alembic é o caminho natural com SQLAlchemy |
| Criptografia de coluna (`pgcrypto`) | Modelo de dados e consultas | Precisa ser decidida antes do schema |
| Rich só na CLI ou também TUI | Muda o escopo do produto | A interface do participante é web, pelo NiceGUI |

---

## 13. Referências

- PERCIVAL, H.; GREGORY, B. *Architecture Patterns with Python: Enabling
  Test-Driven Development, Domain-Driven Design, and Event-Driven
  Microservices*. Sebastopol: O'Reilly, 2020. Disponível em:
  <https://www.cosmicpython.com>.
- EVANS, E. *Domain-Driven Design: Tackling Complexity in the Heart of
  Software*. Boston: Addison-Wesley, 2003.
- NICEGUI. *Documentation*. Disponível em: <https://nicegui.io/documentation>.
- RUFF. *Documentation*. Disponível em: <https://docs.astral.sh/ruff/>.
- PYTEST. *Documentation*. Disponível em: <https://docs.pytest.org>.
- RICH. *Documentation*. Disponível em: <https://rich.readthedocs.io>.
