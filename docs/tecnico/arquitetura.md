# Arquitetura

Decisões de arquitetura e de stack para o schema-check.

**Stack:** Python 3.12+, Rich, ruff, pytest, Docker Compose, Postgres externo.
**Padrão:** *Architecture Patterns with Python* (Percival & Gregory, 2020) — o "Cosmic Python".

---

## 1. Por que Cosmic Python

O projeto tem uma característica que domina todas as outras: **as regras de cálculo são o produto**. Se a fórmula de escore estiver espalhada entre controller, SQL e template, ela deixa de ser auditável — e um resultado que não se consegue auditar não serve para uma dissertação.

Cosmic Python resolve isso separando o modelo de domínio da infraestrutura. O ganho concreto aqui:

| Ganho | Efeito no projeto |
|---|---|
| Domínio puro, sem framework | As fórmulas são testáveis sem banco, sem rede, sem Docker |
| Repository + Unit of Work | Trocar Postgres por outro armazenamento não toca na regra |
| Service layer explícita | Cada caso de uso tem nome, entrada e saída |
| Inversão de dependência | O domínio não importa SQLAlchemy, Rich nem framework web |
| Testes rápidos | Milhares de asserções de escore em segundos |

---

## 2. Camadas e regra de dependência

```mermaid
flowchart TD
    E["entrypoints<br/>CLI (Rich) · web a definir"] --> S["service_layer<br/>casos de uso · comandos · UoW"]
    S --> D["domain<br/>entidades · VOs · regras · escores"]
    A["adapters<br/>ORM · repositórios · exportação"] --> D
    A -. "implementam os protocolos" .-> S
```

A seta de dependência aponta **sempre para dentro**:

- `domain` não importa nada de fora. Nem SQLAlchemy, nem Rich, nem framework web, nem `os`.
- `service_layer` depende de `domain` e de abstrações (protocolos).
- `adapters` dependem de `domain` e implementam as abstrações.
- `entrypoints` dependem de `service_layer`.

Se um dia for preciso importar `sqlalchemy` dentro de `domain/`, a resposta é não — o dado entra por repositório.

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
- não existe duas respostas para o mesmo item;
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

São o coração auditável do projeto. Cada uma tem uma referência na documentação de regras de negócio.

### 3.4 Modelos de domínio

O agrupamento dos 18 esquemas não é constante no código: é **configuração**, com dois modelos e regras de agregação distintas.

| Modelo | Domínios | Agregação | Fonte |
|---|---|---|---|
| `5-dominios` (padrão) | 5 | `SOMA` | Young, Klosko & Weishaar (2003) |
| `4-dominios` | 4 | `MEDIA_DAS_SUBESCALAS` | Bach, Lockwood & Young (2018), Tabela 2 |

`domain/dominios.py` valida na importação que cada modelo cobre os 18 esquemas exatamente uma vez e que a quantidade de domínios é a esperada. `obter_modelo()` aceita o identificador como texto e falha com mensagem explícita para modelo desconhecido.

O modelo escolhido entra no `Resultado` e na exportação. Sem esse registro o escore de domínio não é reproduzível — e escores calculados em modelos diferentes não são comparáveis.

### 3.5 Configuração de sessão e montagem

`domain/protocolos.py` define `Protocolo`, `Armadilha`, `Tempo`, `ProtocoloConfig` e `ConfiguracaoSessao`. `domain/sessao.py` define `Item`, `Bloco`, `BancoDeItens` e `planejar_sessao()`.

| Regra | Onde é garantida |
|---|---|
| Protocolo repetido na sessão | `ConfiguracaoSessao` |
| YSQ exige modelo de domínios; Lifetraps o proíbe | `ConfiguracaoSessao` |
| Triagem exige infância + agora | `ProtocoloConfig` |
| Teste de capítulo exige ao menos uma armadilha | `ProtocoloConfig` |
| Item de outro protocolo ou de outra armadilha | `planejar_sessao` |
| Ordem dos blocos = ordem da configuração | `planejar_sessao` |
| Braços com conteúdo idêntico, só a ordem muda | `ConfiguracaoEstudo` |

`domain/estudo.py` fecha o desenho da coleta: `ConfiguracaoEstudo` recebe os dois protocolos e o modelo de domínios, e `sessao(braco)` devolve a sessão na ordem do braço. Os dois braços têm conteúdo idêntico; só a ordem muda — invariante coberta por teste.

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

O planejador não conhece o texto dos itens: recebe um `BancoDeItens` e pede por `(protocolo, versão, armadilha)`. O adaptador do arquivo licenciado implementa esse protocolo; os testes usam um banco sintético, sem nenhum item real.

A configuração pertence à **coleta**, não ao participante. O que varia por participante é o braço e ajustes de acessibilidade. Ver [Especificação › Escopo do sistema](../especificacao/escopo.md).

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

Regra: **repositório devolve objeto de domínio, nunca objeto ORM**. Se o `Row` do SQLAlchemy vaza para o serviço, a separação morreu.

### 4.2 Unit of Work

Uma transação por caso de uso. Consentimento, respostas, resultado e auditoria entram juntos ou não entram.

```python
with uow:
    uow.aplicacoes.adicionar(aplicacao)
    uow.auditoria.registrar(evento)
    uow.commit()
```

O `commit` é o único ponto que fala com o banco. Exceção no meio → rollback → nada persistido.

---

## 5. Camada de serviço

Casos de uso, um por operação de negócio. Recebem comando, devolvem resultado. Sem HTTP, sem SQL, sem Rich.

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

O handler orquestra; a regra fica no domínio. Handler com `if` de cálculo é sinal de que a regra vazou.

```mermaid
sequenceDiagram
    participant CLI
    participant Handler
    participant UoW
    participant Repo as Repositório
    participant DB as Postgres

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

## 6. Onde entra o Rich

Rich é biblioteca de **terminal**. O projeto é uma aplicação web. Isso exige uma decisão explícita, e a adotada é:

> **Rich é a camada de apresentação da CLI do pesquisador. Não é a interface do participante.**

Papéis concretos:

| Uso | Exemplo |
|---|---|
| Tabela de escores no terminal | `schema-check escores --coleta 2026-01` |
| Progresso de carga do banco de itens | barra de progresso na validação do instrumento |
| Diagnóstico de conexão | painel com versão do Postgres, latência, `sslmode` em uso |
| Exportação | resumo do que foi exportado, contagens, caminho do arquivo |
| Modo demonstração | execução com dados sintéticos, sem persistência |

Regras:

- Rich **nunca** é importado em `domain/` nem em `service_layer/`.
- A CLI é fina: formata e chama casos de uso.
- Toda saída testável: `Console(file=StringIO())`, para que os testes não dependam do terminal.

> **Ponto a confirmar:** se a intenção for uma interface de terminal para o participante (TUI), isso substitui o "app web" e muda o escopo. A documentação atual assume web para o participante e Rich para o pesquisador.

---

## 7. Estrutura de diretórios

```
src/schema_check/
├─ domain/
│  ├─ instrumento.py        # Instrumento, Item, escala
│  ├─ aplicacao.py          # Aplicacao, Resposta, Consentimento
│  ├─ esquemas.py           # os 18 EIDs, com identificadores estáveis
│  ├─ dominios.py           # modelos de 5 e 4 domínios + agregação
│  ├─ protocolos.py         # YSQ/Lifetraps, tempos, configuração da sessão
│  ├─ estudo.py             # dois instrumentos, braços contrabalanceados
│  ├─ sessao.py             # montagem dos blocos a partir da configuração
│  ├─ escores.py            # funções puras de cálculo
│  ├─ valores.py            # VOs
│  └─ erros.py
├─ service_layer/
│  ├─ comandos.py
│  ├─ handlers.py
│  └─ unit_of_work.py       # protocolo
├─ adapters/
│  ├─ orm.py                # mapeamento SQLAlchemy
│  ├─ repositorio.py        # implementações
│  ├─ uow_sqlalchemy.py
│  ├─ instrumento_arquivo.py
│  └─ exportacao_csv.py
├─ entrypoints/
│  ├─ cli.py                # Rich
│  └─ web/                  # framework a definir
└─ config.py

tests/
├─ unit/                    # domínio e handlers, sem I/O
├─ integration/             # repositórios contra Postgres real
├─ e2e/                     # CLI e fluxo completo
└─ conftest.py
```

---

## 8. Estratégia de testes

Três camadas, com fronteiras claras. O objetivo é que a maior parte dos testes rode sem banco.

### 8.1 Unitários — domínio

Sem I/O, sem mock, sem fixture de banco. Testam as fórmulas.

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
- resultado é determinístico e não depende da ordem de entrada.

### 8.2 Unitários — handlers

Handlers testados com um `FakeUnitOfWork` em memória. Sem Postgres, sem Docker.

### 8.3 Integração — repositórios

Contra um **Postgres real**, nunca SQLite: o projeto usa Postgres, e comportamento de tipo, transação e constraint difere. `testcontainers` sobe o banco no teste.

O que cobrir:

- round-trip de agregado (salvar → ler → igual);
- rollback de UoW em exceção;
- constraint de unicidade (duas respostas para o mesmo item);
- migração aplicada do zero.

### 8.4 E2E — CLI

Exercitam o caminho completo com dados sintéticos. Rich com `Console(file=StringIO())`.

### 8.5 Marcação

```bash
pytest -m unit          # rápido, sem Docker
pytest -m integration   # exige Postgres
pytest -m e2e
```

`pytest -m "not integration"` deve rodar em qualquer máquina, sem infraestrutura.

---

## 9. Qualidade de código

| Ferramenta | Papel | Configuração |
|---|---|---|
| **ruff** (lint) | Estilo, imports, bugs comuns | `pyproject.toml`, `select = [E, F, I, UP, B, SIM, C4, PT, RUF]` |
| **ruff** (format) | Formatação | `line-length = 100`, aspas duplas |
| **pytest** | Testes | `--strict-markers`, marcadores `unit`/`integration`/`e2e` |
| **coverage** | Cobertura | `branch = true` |

Comandos de referência:

```bash
ruff check .
ruff format --check .
pytest -m "not integration"
```

Cobertura é indicador, não meta. Um domínio com 100% de linha e zero teste de invariante é pior que 80% com invariantes cobertas.

---

## 10. Anti-padrões a evitar

| Anti-padrão | Por que é problema aqui |
|---|---|
| Fórmula de escore no SQL ou no template | Deixa de ser auditável e testável |
| Domínio importando SQLAlchemy | Acopla a regra ao banco; mata o teste rápido |
| Repositório devolvendo objeto ORM | Vaza infraestrutura para o serviço |
| Regra de negócio no controller/CLI | Duplica a regra em cada entrada |
| Domínio anêmico com tudo no serviço | A regra perde o lugar natural |
| Mock de repositório em teste de domínio | Testa o mock, não a regra |
| SQLite no teste de integração | Esconde diferenças reais do Postgres |

---

## 11. Decisões pendentes

| Decisão | Impacto | Observação |
|---|---|---|
| Framework web | Define `entrypoints/web` | O domínio não depende da escolha; pode ser decidido depois |
| Ferramenta de migração | Schema do banco | Alembic é o caminho natural com SQLAlchemy |
| Rich só em CLI ou também TUI | Muda o escopo do produto | Ver §6 |
| Criptografia de coluna (`pgcrypto`) | Modelo de dados e consultas | Precisa ser decidida antes do schema |

---

## 12. Referências

- PERCIVAL, H.; GREGORY, B. *Architecture Patterns with Python: Enabling Test-Driven Development, Domain-Driven Design, and Event-Driven Microservices*. Sebastopol: O'Reilly, 2020. Disponível em: <https://www.cosmicpython.com>.
- EVANS, E. *Domain-Driven Design: Tackling Complexity in the Heart of Software*. Boston: Addison-Wesley, 2003.
- RUFF. *Documentation*. Disponível em: <https://docs.astral.sh/ruff/>.
- PYTEST. *Documentation*. Disponível em: <https://docs.pytest.org>.
- RICH. *Documentation*. Disponível em: <https://rich.readthedocs.io>.
