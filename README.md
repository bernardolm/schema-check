# schema-check

**Ferramenta de coleta e correção de instrumentos de Terapia do Esquema para uma pesquisa de mestrado.**

> **Status:** fase 0 — documentação. Ainda não existe código de aplicação, banco de itens nem motor de escore. Este repositório contém apenas o estudo que fundamenta o projeto.
>
> **Glossário:** [`docs/01-dominio/glossario.md`](docs/01-dominio/glossario.md) — termos, siglas e notação usados no projeto.

---

## Sumário

1. [Sobre este projeto](#1-sobre-este-projeto)
2. [Contexto da pesquisa](#2-contexto-da-pesquisa)
3. [Fundamentação científica](#3-fundamentação-científica)
4. [Exigências científicas da coleta](#4-exigências-científicas-da-coleta)
5. [Modelo de pontuação e índices](#5-modelo-de-pontuação-e-índices)
6. [Princípios do projeto](#6-princípios-do-projeto)
7. [Ética em pesquisa e conformidade](#7-ética-em-pesquisa-e-conformidade)
8. [Escopo](#8-escopo)
9. [Requisitos](#9-requisitos)
10. [Arquitetura](#10-arquitetura)
11. [Etapas](#11-etapas)
12. [Documentação planejada](#12-documentação-planejada)
13. [Riscos](#13-riscos)
14. [Referências](#14-referências)
15. [Aviso](#15-aviso)

---

## 1. Sobre este projeto

Este repositório documenta o **schema-check**, uma ferramenta web para aplicar, corrigir e tabular os instrumentos de identificação de esquemas da Terapia do Esquema em contexto de pesquisa.

A ferramenta é desenvolvida para a **dissertação de mestrado** do meu psicólogo, que a utilizará para coletar dados de participantes que consentirem por escrito em participar do estudo. Os dados coletados são anonimizados e servem de insumo para a análise da pesquisa.

Meu papel aqui é de **desenvolvimento e documentação técnica**. Não sou pesquisador, não defino o desenho do estudo e não tenho acesso aos dados identificáveis dos participantes. O pesquisador responsável é o meu psicólogo, e é ele quem responde perante o Comitê de Ética em Pesquisa da universidade.

**O que é:** uma calculadora de instrumento. Padroniza a aplicação, garante o cálculo correto dos escores e exporta dados rastreáveis e anonimizados.

**O que não é:** um produto, um serviço, um instrumento diagnóstico, um gerador de laudo ou uma ferramenta de autoavaliação aberta ao público.

### 1.1 O limite de escopo

A ferramenta vai até onde termina a automação. O que vem depois é ato clínico, e não é automatizável.

```mermaid
flowchart LR
    subgraph ferramenta["Ferramenta"]
        A["TCLE + consentimento"] --> B["Aplicação dos itens"] --> C["Cálculo dos escores"] --> D["Exportação da tabela"]
    end

    subgraph psicologo["Psicólogo"]
        E["Anamnese e prontuário"] --> F["Interpretação clínica"] --> G["Laudo"]
    end

    D --> E
```

Não existe, no escopo deste projeto, geração automática de texto interpretativo, de parecer ou de laudo. A saída da ferramenta é uma **tabela de escores** — e nada além disso. O psicólogo a utiliza como insumo, ao lado do material que já produz na anamnese.

---

## 2. Contexto da pesquisa

### 2.1 O estudo

- **Natureza:** pesquisa de mestrado, vinculada a um programa de pós-graduação e submetida ao Comitê de Ética em Pesquisa (CEP) da universidade.
- **Instrumentos:** o **YSQ-S3** (90 itens, 18 esquemas), na versão brasileira validada, e a **triagem Lifetraps** (22 afirmações, 11 armadilhas, respondida para a infância e para os últimos seis meses). Ver [§3.4](#34-dois-protocolos-distintos).
- **Participantes:** pessoas que autorizarem por escrito a participação, após leitura do Termo de Consentimento Livre e Esclarecido (TCLE).
- **Dados:** respostas aos itens, escores calculados e metadados de aplicação. Sem identificação nominal. Destinados exclusivamente à análise da dissertação.
- **Fontes:** os dois livros de referência, em exemplares próprios com comprovante de compra, e o material licenciado do instrumento. Ver [§7.4](#74-direitos-autorais-e-licenciamento).
- **Produto final:** dissertação de mestrado. Não há publicação comercial, venda, licenciamento da ferramenta ou distribuição dos dados.

### 2.2 Por que a ferramenta existe

A correção desses instrumentos é trabalhosa e fácil de errar: são 90 itens, 18 subescalas de 5 itens, somas, médias, contagem de itens extremos e agregação por domínio. Feita à mão ou em planilha, a correção vira uma caixa-preta — e um dado que não se consegue reproduzir não serve para uma dissertação.

O schema-check resolve quatro problemas concretos de uma coleta de pesquisa:

- **Padronização.** Todos os participantes respondem ao mesmo instrumento, na mesma ordem, com as mesmas regras de validação.
- **Correção determinística.** O escore é calculado por um algoritmo versionado, não por planilha editada à mão.
- **Rastreabilidade.** Cada registro carrega a versão do instrumento e a versão do algoritmo que o produziu.
- **Anonimização desde a origem.** O banco nasce com código de participante, não com nome.

### 2.3 Meu papel e o que ele não é

Sou paciente do pesquisador e, ao mesmo tempo, desenvolvedor da ferramenta. Essa dupla posição é legítima, mas precisa ser **declarada ao CEP** e tratada com cuidado — ver [§7.6](#76-vínculo-terapêutico-e-pesquisa).

Em concreto, isso significa que:

- não participo da coleta;
- não tenho acesso à chave que liga código de participante a pessoa;
- não participo da análise dos dados;
- não influencio o desenho do estudo.

---

## 3. Fundamentação científica

### 3.1 Terapia do Esquema: o modelo teórico

Young ampliou o modelo cognitivo de Beck ao propor que crenças centrais disfuncionais se organizam em estruturas estáveis, formadas na infância e adolescência a partir da interação entre temperamento e experiências com cuidadores. Essas estruturas — os **Esquemas Iniciais Desadaptativos (EIDs)** — são:

- **ativadas por eventos relevantes** e não necessariamente conscientes;
- **generalizadas e rígidas**, resistentes à mudança;
- **organizadas em domínios** que correspondem a necessidades emocionais básicas não atendidas.

Young postula cinco necessidades emocionais básicas cuja frustração origina os esquemas:

1. vínculos seguros com outros;
2. autonomia, competência e senso de identidade;
3. liberdade para expressar necessidades e emoções válidas;
4. espontaneidade e brincadeira;
5. limites realistas e autocontrole.

A esses esquemas somam-se **respostas de enfrentamento** (rendição, evitação, hipercompensação) e, no modelo ampliado, os **modos esquemáticos** — estados momentâneos que combinam esquemas e estratégias ativas.

### 3.2 Os 18 EIDs e os 5 domínios

| Domínio | Esquemas |
|---|---|
| **Desconexão e Rejeição** | Privação Emocional; Abandono/Instabilidade; Desconfiança/Abuso; Isolamento Social/Alienação; Defectividade/Vergonha |
| **Autonomia e Desempenho Prejudicados** | Dependência/Incompetência; Vulnerabilidade ao Dano ou Doença; Emaranhamento/Self subdesenvolvido; Fracasso |
| **Limites Prejudicados** | Arrogo/Grandiosidade; Autocontrole/Autodisciplina Insuficientes |
| **Orientação para o Outro** | Subjugação; Autossacrifício; Busca de Aprovação/Reconhecimento |
| **Supervigilância e Inibição** | Negatividade/Pessimismo; Inibição Emocional; Padrões Inflexíveis/Hipercriticidade; Postura Punitiva |

> **Nota científica relevante:** a estrutura de cinco domínios é a de Young, Klosko & Weishaar (2003). A análise fatorial de Bach, Lockwood & Young (2018) sustenta **quatro** domínios — mas não por simples fusão dos dois últimos: **oito esquemas mudam de domínio** e dois domínios deixam de existir. O detalhamento está na [§5.4](#54-escores-por-domínio). A ferramenta trata o recorte como **configuração por coleta**, com o modelo de cinco como padrão, e nunca apresenta a divisão em domínios como fato único e definitivo.

### 3.3 Instrumentos de avaliação

| Instrumento | Itens | Esquemas | Uso |
|---|---|---|---|
| **YSQ-L3** (Young Schema Questionnaire – Long Form 3) | 232 | 18 | Quadro clínico detalhado; maior nuance por esquema |
| **YSQ-S3** (Short Form 3) | 90 | 18 | Versão mais usada em pesquisa; 5 itens por esquema |
| **YSQ-R** (Revised, derivado por Rasch) | 116 | 20 | Amplitude do formato longo com extensão do breve |
| **YPI** (Young Parenting Inventory) | — | — | Origens parentais dos esquemas |
| **YCI** (Young Compensation Inventory) | — | — | Estratégias de hipercompensação |
| **YRAI** (Young–Rygh Avoidance Inventory) | — | — | Estratégias de evitação |
| **SMI** (Schema Mode Inventory) | 118 (versão breve) | 14 modos | Modos esquemáticos |

Escala de resposta comum aos questionários de esquemas: **Likert de 6 pontos**, de `1 = completamente falso em relação a mim` a `6 = descreve-me perfeitamente`. A instrução original pede que o respondente avalie o que **sente** emocionalmente, e não o que pensa ser verdade — a lacuna entre essas duas coisas é justamente onde os esquemas operam.

Os dois instrumentos usados na coleta são o **YSQ-S3**, por ser o mais usado em pesquisa e o que tem adaptação brasileira publicada, e a **triagem Lifetraps**, que entra como segundo instrumento — separado, não derivado do primeiro.

> **Nota sobre as fontes:** o livro *Terapia do Esquema* (2003; ed. brasileira de 2008) apresenta o modelo e a definição dos 18 esquemas, mas **não contém os itens do YSQ-S3** — que é de 2005, posterior à obra. Os itens vêm do material licenciado. Já o questionário de lifetraps está integralmente em *Reinvente sua Vida*. Ver [§7.4](#74-direitos-autorais-e-licenciamento).

### 3.4 Dois protocolos distintos

O estudo é motivado por duas obras, que descrevem **instrumentos diferentes** e não devem ser confundidos no código nem na análise:

**a) *Terapia do Esquema: Guia de Técnicas Cognitivo-Comportamentais Inovadoras*** (Young, Klosko & Weishaar, 2003; ed. brasileira Artmed, 2008)
Obra de referência clínica. Descreve o modelo completo, o YSQ e suas formas, e a lógica de escore por subescala. É a base teórica do projeto.

**b) *Reinvente sua Vida*** (Young & Klosko, 1994)
Obra de autoajuda clínica, que apresenta o conceito de **"armadilhas da vida" (lifetraps)** — 11 armadilhas, derivadas dos esquemas, agrupadas em seis áreas:

| Área | Armadilhas |
|---|---|
| Segurança básica | Abandono; Desconfiança e Abuso |
| Conexão com os outros | Privação Emocional; Exclusão Social |
| Autonomia | Dependência; Vulnerabilidade |
| Autoestima | Defectividade; Fracasso |
| Expressão de si | Subjugação; Padrões Inflexíveis |
| Limites realistas | Arrogo |

O livro traz um **questionário de triagem de 22 afirmações**, respondido duas vezes — como a pessoa era **na infância** (até os 12 anos) e como é **agora** (últimos seis meses). A lógica de escore é diferente da do YSQ: para cada armadilha, toma-se o **maior** entre os quatro escores (dois itens × dois tempos) e sinaliza-se a armadilha quando esse valor é **≥ 4**. Cada capítulo traz ainda um teste mais detalhado de 10 itens, com faixas de interpretação de 10 a 60.

> **Decisão de projeto:** YSQ e Lifetraps são **protocolos separados**, cada um com seu próprio modelo de dados, regras de escore e faixas de interpretação. Compartilham a teoria; não compartilham a matemática.

```mermaid
flowchart TB
    T["Terapia do Esquema<br/>Young, Klosko & Weishaar (2003)"]

    T --> Y["YSQ-S3<br/>90 itens · 18 esquemas · 5 itens cada"]
    T --> L["Lifetraps<br/>22 afirmações · 11 armadilhas"]

    Y --> Y1["Escala 1–6 · tempo presente"]
    Y1 --> Y2["Escore por esquema<br/>soma, média, itens ≥ 5"]
    Y2 --> Y3["Domínios: 5 ou 4"]

    L --> L1["Escala 1–6 · infância + agora"]
    L1 --> L2["Escore por armadilha<br/>máximo dos 4 valores"]
    L2 --> L3["6 áreas, sem os domínios do YSQ"]

    Y2 -. "não se converte" .-> L2
```

A coleta usa **os dois**, mas não os funde: são aplicados, pontuados e analisados separadamente, com ordem contrabalanceada. O detalhamento está na [§4.7](#47-dois-instrumentos-na-mesma-coleta).

### 3.5 Evidências psicométricas

O YSQ é um dos instrumentos mais estudados da área. Os achados convergem para boa confiabilidade e estrutura fatorial razoável, com fragilidades conhecidas:

| Propriedade | Resultado típico na literatura |
|---|---|
| Consistência interna total | α ≈ 0,96 |
| Consistência interna por subescala | α ≈ 0,62–0,92 (menores em Arrogo/Grandiosidade e Padrões Inflexíveis) |
| Estabilidade teste-reteste | ICC ≈ 0,76–0,94; r ≈ 0,66–0,82 |
| Validade convergente | Correlações consistentes com ansiedade, depressão e modos esquemáticos |
| Estrutura fatorial | 18 fatores de primeira ordem replicados com variações; 5 domínios de segunda ordem com ajuste apenas moderado; modelo de 4 domínios com melhor ajuste |

Pontos de atenção que afetam diretamente a análise da dissertação:

- **Arrogo/Grandiosidade** apresenta consistentemente a menor consistência interna entre versões e países, provavelmente por agregar facetas distintas (superioridade, dificuldade em aceitar "não", desrespeito a regras). Análises nessa subescala devem reportar o α obtido na amostra do estudo, não apenas o da literatura.
- A **validade preditiva** do YSQ-S3 é inferior à do YSQ-L3 e do YSQ-R em alguns grupos clínicos (TEPT, uso de álcool e substâncias), o que recomenda cautela com a versão breve em amostras clínicas específicas.
- Não há **norma brasileira formal** publicada, com pontos de corte e tabela de conversão. Existem dados descritivos de uma amostra ampla de adultos brasileiros (cerca de 1.050 participantes) na dissertação que originou a adaptação — úteis para comparação descritiva, mas insuficientes para sustentar um "percentil da população brasileira". Qualquer número normativo apresentado como tal seria invenção — e, numa dissertação, um erro metodológico.

### 3.6 Evidências de eficácia clínica

A Terapia do Esquema tem base de evidência robusta, especialmente para transtorno de personalidade borderline (TPB) e outros transtornos de personalidade:

- **Giesen-Bloo et al. (2006)** — ECR multicêntrico, 88 pacientes com TPB, 3 anos, ST vs. psicoterapia focada na transferência (TFP). Recuperação: 45,5% vs. 23,8% (RR = 2,18); melhora confiável: 65,9% vs. 42,9%; menor abandono no grupo ST.
- **Bamelis et al. (2014)** — ECR multicêntrico, 323 pacientes com transtornos de personalidade dos clusters C, paranoide, histriônico e narcisista. ST superior a tratamento usual e a psicoterapia orientada à clarificação na recuperação, com menores taxas de abandono.
- **Meta-análises (2023)** — 8 ECRs (587 participantes): efeito moderado de ST sobre sintomas de transtornos de personalidade (g ≈ 0,36), efeito moderado sobre qualidade de vida (g ≈ 0,26) e **redução de EIDs** (g ≈ 0,59). Terapia em grupo mostrou efeito superior à individual nesse conjunto.
- **Oud et al. (2018)** — revisão sistemática de psicoterapias especializadas para TPB: evidência de qualidade moderada de que psicoterapias especializadas reduzem a gravidade global do TPB (SMD ≈ −0,59).

**Por que isso importa para a pesquisa:** o instrumento mede um construto com relevância clínica demonstrada e é sensível a mudança terapêutica. Isso sustenta o uso dos escores como variável de estudo — desde que a interpretação respeite os limites de um autorrelato.

### 3.7 Adaptação brasileira

O YSQ-S3 foi adaptado para o português brasileiro pelo grupo GAAPCC/PUCRS, com autorização expressa de Jeffrey Young:

- **Souza et al. (2020)** — adaptação semântica seguindo tradução, síntese, avaliação por especialistas, avaliação pelo público-alvo, retrotradução e estudo piloto. Amostra de 200 participantes da população geral; α total = 0,965; α por subescala entre 0,67 e 0,92.
- **Souza (2021)** — evidências de validade para a versão brasileira, publicadas em *Trends in Psychology*.
- **Ferronato et al. (2023)** — comparação entre coleta on-line e em papel, com diferença mínima entre modalidades, sustentando a validade da aplicação digital.

Três consequências diretas para a pesquisa:

1. **A versão a usar é a brasileira validada**, não uma tradução improvisada. Traduzir os itens por conta própria mudaria o instrumento e invalidaria a comparação com a literatura.
2. **A aplicação digital é defensável**, segundo Ferronato et al. (2023) — o que sustenta metodologicamente o uso de uma ferramenta web em vez de papel. A citação deve constar do método da dissertação.
3. **A modalidade de coleta deve ser registrada** (presencial em dispositivo, remota, etc.), porque o modo de administração pode influenciar respostas e precisa ser controlado ou reportado.

---

## 4. Exigências científicas da coleta

As perguntas de pesquisa são definidas pelo pesquisador no protocolo aprovado pelo CEP. Esta seção descreve o que a **ferramenta** precisa garantir para que os dados sirvam a essas perguntas.

### 4.1 Fidelidade ao instrumento

- Itens transcritos sem alteração de texto, ordem ou escala.
- Instruções originais preservadas.
- Aviso de copyright mantido na íntegra.
- Nenhuma "melhoria" de redação, nenhum item reescrito, nenhuma subescala encurtada.

### 4.2 Equivalência digital/papel

A literatura sustenta a equivalência entre modalidades (Ferronato et al., 2023), mas ela precisa ser preservada no desenho:

- mesma escala de 6 pontos, com rótulos idênticos;
- mesma ordem de itens;
- sem resposta forçada — o participante pode deixar em branco, e isso é registrado;
- sem cronômetro visível, sem pressão de tempo;
- registro do modo de administração para controle no método.

### 4.3 Completude e qualidade

- Itens em branco são registrados como ausentes, nunca imputados silenciosamente.
- O sistema informa ao participante quantos itens faltam antes da submissão final.
- O pesquisador recebe, por participante, um indicador de completude.
- Tempo de resposta é registrado como metadado, não como critério de exclusão automática.

### 4.4 Reprodutibilidade

- Cada registro carrega: versão do instrumento, versão do algoritmo de escore, data e hora, modo de administração.
- Recalcular um escore de seis meses atrás deve produzir o mesmo número.
- Mudanças de regra exigem nova versão; versões antigas permanecem disponíveis para reprocessamento.

### 4.5 Exportação

- Exportação em formato tabular plano (CSV) e em JSON, prontos para R, Python ou SPSS.
- Uma linha por participante, uma coluna por item, mais colunas de escores calculados.
- Dicionário de dados documentado, com o significado de cada coluna.
- Exportação nunca inclui dados identificáveis — porque eles não existem no banco.

### 4.6 Anonimização

Ver [§7.3](#73-anonimização-e-lgpd). Em resumo: o banco armazena apenas código de participante; a chave de ligação fica com o pesquisador, fora da aplicação.

### 4.7 Dois instrumentos na mesma coleta

A coleta aplica **YSQ-S3 e triagem Lifetraps**, mas os trata como dois instrumentos distintos — não como duas partes de um mesmo escore.

```mermaid
flowchart LR
    subgraph a["Braço A"]
        A1["YSQ-S3<br/>90 itens"] --> A2["Triagem Lifetraps<br/>22 × 2 tempos"]
    end

    subgraph b["Braço B"]
        B1["Triagem Lifetraps<br/>22 × 2 tempos"] --> B2["YSQ-S3<br/>90 itens"]
    end
```

| Regra | Consequência |
|---|---|
| **Análise separada** | Escores de YSQ e de Lifetraps são calculados, armazenados e exportados em grupos separados. Nenhum índice combina os dois. |
| **Ordem contrabalanceada** | Dois braços com conteúdo idêntico: YSQ→Lifetraps e Lifetraps→YSQ. O braço é registrado em cada sessão e entra na análise. |
| **Alocação fora da ferramenta** | A distribuição dos participantes entre os braços é decisão do protocolo, feita pelo pesquisador. A ferramenta registra o braço; não sorteia. |
| **Custo de resposta reportado** | 90 + 44 = **134 respostas** por participante. O número vai para o TCLE e para o método. |
| **Sem conversão entre instrumentos** | Não se deriva armadilha a partir de esquema, nem esquema a partir de armadilha. Ver [§3.4](#34-dois-protocolos-distintos). |

**Por que contrabalancear:** os dois instrumentos pedem autorrelato sobre conteúdo semelhante. Aplicar sempre na mesma ordem confunde efeito de instrumento com efeito de ordem (fadiga, priming, aprendizagem). Com dois braços, o efeito de ordem se distribui e pode ser testado.

**O que o contrabalanceamento não resolve:** a triagem Lifetraps pergunta pela infância e pelos últimos seis meses; o YSQ pergunta pelo presente de forma geral. São janelas diferentes, e isso não se corrige com ordem — só com interpretação cautelosa.

**Na análise:** o braço entra como variável de controle. Se houver efeito de ordem, ele é reportado, não escondido. E os dois instrumentos não podem ser somados nem usados como se medissem a mesma coisa.

---

## 5. Modelo de pontuação e índices

Esta seção é o núcleo técnico do projeto e a base do documento de regras de negócio a ser produzido.

```mermaid
flowchart LR
    R["Respostas 1–6"]

    R --> Y["YSQ<br/>escore por esquema<br/>S_s · M_s · C_s"]
    R --> L["Lifetraps<br/>escore por armadilha<br/>máximo de 4 valores"]

    Y --> I["Indicadores<br/>M_s ≥ 4 · C_s ≥ 3"]
    Y --> D["Domínios<br/>5: soma · 4: média"]
```

### 5.1 Notação

| Símbolo | Significado |
|---|---|
| `x_i` | Resposta ao item `i`, em `{1, 2, 3, 4, 5, 6}` |
| `I_s` | Conjunto de itens da subescala do esquema `s` (5 itens no YSQ-S3) |
| `S_s` | Escore bruto (soma) do esquema `s` |
| `M_s` | Escore médio do esquema `s` |
| `C_s` | Contagem de itens com escore extremo no esquema `s` |
| `d` | Domínio de esquemas |
| `D_d` | Escore do domínio `d` |

### 5.2 Fórmulas — YSQ

**Escore bruto por esquema** (faixa 5–30 no YSQ-S3):

```
S_s = Σ x_i,  para todo i ∈ I_s
```

**Escore médio por esquema** (faixa 1–6):

```
M_s = S_s / |I_s|
```

A média é o escore de referência na literatura: Rijkeboer et al. (2005) mostraram que a média tem melhor valor preditivo para psicopatologia do que a contagem de escores extremos.

**Contagem de itens extremos:**

```
C_s = |{ i ∈ I_s : x_i ≥ 5 }|
```

### 5.3 Indicadores de ativação

Dois critérios independentes, ambos com lastro na literatura:

| Indicador | Regra | Origem |
|---|---|---|
| **Ativação clínica por média** | `M_s ≥ 4,0` | Prática consolidada nos estudos do YSQ-L3/YSQ-S3 |
| **Relevância clínica por itens extremos** | `C_s ≥ 3` | Young, Klosko & Weishaar (2003, p. 75) |

O segundo critério merece destaque: Young e colaboradores observaram clinicamente que, quando um paciente pontua 5 ou 6 em **três ou mais itens** de um mesmo esquema, esse esquema costuma ser relevante e digno de exploração — mesmo que a média fique abaixo de 4. Isso ocorre porque a média dilui escores muito altos em um conjunto de itens moderados.

A ferramenta deve calcular e exportar os dois indicadores **separadamente**, e não colapsá-los em um único "esquema ativo". São informações distintas: intensidade média vs. presença de conteúdo extremo. Se a pesquisa usar apenas um deles como variável, essa escolha deve estar justificada no método.

> **Limite de escopo:** os indicadores são **resultados de cálculo**, não conclusões clínicas. A ferramenta informa "média ≥ 4,0" e "3 itens com escore 5 ou 6". Dizer o que isso significa para aquele paciente é leitura do psicólogo, feita sobre a anamnese e o prontuário.

### 5.4 Escores por domínio

O YSQ-S3 **não traz regra oficial de escore por domínio no manual**. A ferramenta oferece dois recortes, **configuráveis por coleta**, cada um com sua composição e sua regra de agregação:

| Modelo | Domínios | Agregação | Origem |
|---|---|---|---|
| **5 domínios** (padrão) | 5 | soma dos escores brutos dos esquemas | Young, Klosko & Weishaar (2003) — agrupamento teórico |
| **4 domínios** | 4 | média dos escores dos esquemas | Bach, Lockwood & Young (2018), Tabela 2 |

**Os dois modelos não são o mesmo conjunto com outro nome.** Oito esquemas mudam de domínio, e "Orientação para o Outro" e "Supervigilância e Inibição" deixam de existir no recorte de quatro:

| Esquema | 5 domínios | 4 domínios |
|---|---|---|
| Abandono/Instabilidade | Desconexão e Rejeição | Autonomia e Desempenho |
| Subjugação | Orientação para o Outro | Autonomia e Desempenho |
| Busca de Aprovação/Reconhecimento | Orientação para o Outro | Limites Prejudicados |
| Autossacrifício | Orientação para o Outro | Responsabilidade e Padrões Excessivos |
| Negatividade/Pessimismo | Supervigilância e Inibição | Desconexão e Rejeição |
| Inibição Emocional | Supervigilância e Inibição | Desconexão e Rejeição |
| Padrões Inflexíveis/Hipercriticidade | Supervigilância e Inibição | Responsabilidade e Padrões Excessivos |
| Postura Punitiva | Supervigilância e Inibição | Responsabilidade e Padrões Excessivos |

Os outros dez esquemas permanecem no mesmo domínio nos dois recortes.

**Fórmulas:**

```
5 domínios:  D_d = Σ S_s            (soma dos escores brutos)
4 domínios:  D_d = (1/|d|) Σ M_s    (média das médias; escala 1–6)
```

Onde `S_s` é a soma bruta do esquema (5–30 no YSQ-S3) e `M_s` é a média (1–6).

**Sobre a comparabilidade:**

- No modelo de 5 domínios, os domínios têm de 2 a 5 esquemas; a soma bruta **não é comparável entre domínios**.
- No modelo de 4 domínios, a chave de Bach et al. define o escore como **média dos escores dos esquemas**, o que devolve a escala 1–6 e torna os domínios comparáveis entre si.
- Os dois modelos produzem escores em **escalas diferentes**. Comparar `D_d` calculado em um modelo com `D_d` do outro é comparar coisas distintas.
- Como o YSQ-S3 tem 5 itens por esquema, a média das médias coincide com a média por item do domínio. No YSQ-L3, com subescalas de tamanhos desiguais, as duas não coincidem — e a regra de Bach prevalece quando esse modelo for escolhido.

> **Ressalva:** a média por item é uma conveniência de leitura, não um escore validado. Se for usada como variável na dissertação, precisa ser justificada e rotulada como tal.

> **Registro obrigatório:** o modelo escolhido, sua versão e a regra de agregação entram nos metadados de cada resultado e na exportação. Sem isso, o escore de domínio não é reproduzível.

### 5.5 Protocolo Lifetraps (*Reinvente sua Vida*)

Para cada armadilha `t`, com dois itens `{i, j}` respondidos em dois tempos (`infância`, `agora`):

```
H_t = max( x_i^infância , x_j^infância , x_i^agora , x_j^agora )
```

**Sinalização:** armadilha provavelmente presente se `H_t ≥ 4`.

**Testes detalhados por capítulo** (10 itens, faixa 10–60):

| Faixa | Interpretação |
|---|---|
| 10–19 | Muito baixa — provavelmente não se aplica |
| 20–29 | Baixa — pode se aplicar ocasionalmente |
| 30–39 | Moderada — é uma questão na vida da pessoa |
| 40–49 | Alta — armadilha definitivamente importante |
| 50–60 | Muito alta — provavelmente uma das armadilhas centrais |

### 5.6 Índices e níveis de intensidade

A expressão "índices que identificam esquemas e seu nível" pede uma camada de síntese. É aqui que o rigor importa mais, porque é fácil inventar um número com aparência científica e sem validade — e, numa dissertação, isso contamina o resultado.

**Regra do projeto:** nenhum índice é calculado sem (a) fórmula pública e documentada, (b) fonte ou justificativa explícita, (c) rótulo de "exploratório" quando não validado, e (d) registro da versão do algoritmo.

Índices candidatos, em ordem crescente de exigência:

1. **Contagem de esquemas ativos** — número de esquemas com `M_s ≥ 4` e/ou `C_s ≥ 3`. Descritivo, sem pretensão normativa.
2. **Carga esquemática global** — média das 18 médias: `(1/18) Σ M_s`. Comparável entre participantes da mesma amostra; não é escore normativo.
3. **Escore padronizado (z / T)** — `z_s = (M_s − μ_s) / σ_s`, com `T_s = 50 + 10·z_s`. Só faz sentido **dentro da própria amostra** do estudo (z intra-amostra) ou com normas externas declaradas. Sem normas brasileiras publicadas, esse índice fica restrito à padronização interna.
4. **Ordenação descritiva** — os esquemas listados por intensidade, com marcação dos que atingem os limiares calculados. É uma tabela ordenada, não um perfil interpretado.

A literatura estabelece com clareza apenas o limiar `≥ 4` para significância clínica. Faixas intermediárias ("baixo/moderado/elevado") variam entre estudos, manuais e normas nacionais, e o *Interpretation Grid* oficial do YSQ-L3 é material licenciado. Por isso, a ferramenta não atribui rótulos clínicos: ela apenas agrupa os escores em faixas **descritivas**, explicitamente apresentadas como hipótese de leitura:

| Faixa | Intervalo de `M_s` | Descrição |
|---|---|---|
| 1 | `1,0 – 2,4` | Faixa inferior |
| 2 | `2,5 – 3,4` | Faixa intermediária inferior |
| 3 | `3,5 – 3,9` | Faixa intermediária superior |
| 4 | `≥ 4,0` | Acima do limiar de 4,0 |

### 5.7 Dados ausentes

Regra provisória, a ser confirmada no protocolo de pesquisa:

- item não respondido é **registrado e sinalizado**; nunca imputado de forma silenciosa;
- até 15% de itens ausentes por subescala → imputação **explícita** pela média dos itens respondidos da mesma subescala, com a decisão registrada no registro do participante (prática adotada na literatura de normatização do YSQ);
- acima de 15% → subescala **não calculada**, com resultado parcial e sem indicação de ativação para essa subescala.

> **Atenção metodológica:** qualquer imputação é uma decisão analítica e precisa estar descrita no método da dissertação. A ferramenta registra a decisão; ela não decide sozinha.

---

## 6. Princípios do projeto

1. **Rastreabilidade da regra.** Toda fórmula e todo ponto de corte têm uma referência identificável (obra, página, artigo, manual). Regras sem fonte são marcadas como hipótese.
2. **Versionamento do instrumento e do algoritmo.** Um resultado de hoje deve ser reproduzível daqui a cinco anos. Versão do formulário, versão das regras e data de cálculo ficam gravadas.
3. **Separação entre medida e interpretação.** A ferramenta calcula escores; a interpretação é ato do pesquisador.
4. **Nada de caixa-preta.** Nenhum número aparece sem a memória de cálculo acessível.
5. **Assimetria de evidência explícita.** A interface e o dicionário de dados distinguem: *evidência consolidada* / *material licenciado* / *hipótese do projeto*.
6. **Conservadorismo na linguagem.** "Indica expressão elevada do esquema X" — nunca "você tem o esquema X" ou "diagnóstico de...".
7. **Reprodutibilidade.** Cálculos usam aritmética decimal determinística, com regra de arredondamento única e documentada.
8. **Integridade dos dados de pesquisa.** Nenhum registro é editado após a submissão sem trilha de auditoria. Correções são aditivas e registradas, nunca sobrescritas.
9. **Anonimização na origem.** O banco não recebe dado identificável — não é uma etapa posterior de limpeza.

---

## 7. Ética em pesquisa e conformidade

Esta seção não é burocracia. É o que separa uma ferramenta de coleta de dados de um problema ético.

### 7.1 CEP e CONEP

A pesquisa com seres humanos no Brasil exige aprovação de um **Comitê de Ética em Pesquisa** credenciado, com registro na **Plataforma Brasil**, conforme a Resolução CNS nº 466/2012 e, no que couber, a Resolução CNS nº 510/2016.

```mermaid
flowchart LR
    P["Protocolo e TCLE"] --> CEP["CEP"]
    CEP --> CAAE["CAAE + parecer favorável"]
    CAAE --> COL["Coleta"]
    COL -. "mudança de item, ordem ou texto" .-> EM["Emenda ao CEP"]
    EM --> CEP
```

Consequências operacionais para a ferramenta:

| Exigência | Implicação |
|---|---|
| Aprovação prévia | **Nenhuma coleta** pode ocorrer antes do parecer favorável. O sistema deve poder operar em modo "demonstração" sem gravar dados. |
| Número do CAAE | Registrado na configuração da coleta e nos metadados de cada sessão. |
| Protocolo aprovado | O instrumento, as instruções e o TCLE aplicados devem ser exatamente os aprovados. |
| Emenda | Mudança de item, de ordem ou de texto exige emenda ao CEP antes de entrar em uso. |
| Relatório | A ferramenta deve permitir exportar o quantitativo de coletas para o relatório final. |

### 7.2 TCLE e consentimento

O **Termo de Consentimento Livre e Esclarecido** é a base da participação. A ferramenta precisa tratá-lo como parte do fluxo, não como anexo:

```mermaid
flowchart TD
    A["Coleta cadastrada<br/>CAAE + versão do TCLE"] --> B["Participante lê o TCLE"]
    B --> C{"Consente?"}
    C -- "Não" --> D["Encerra sem coleta"]
    C -- "Sim" --> E["Consentimento registrado<br/>versão + data/hora"]
    E --> F["Aplicação dos instrumentos"]
    F --> G{"Interrompe?"}
    G -- "Sim" --> H["Interrupção registrada"]
    G -- "Não" --> I["Submissão e cálculo"]
    H --> J["Retirada posterior<br/>exclusão auditável"]
```

- o participante lê o TCLE **antes** de qualquer item do instrumento;
- o consentimento é registrado com **versão do TCLE** e **data/hora**, sem exigir assinatura nominal no sistema (a via assinada fica com o pesquisador, em papel ou plataforma institucional);
- o participante pode **interromper a qualquer momento**, e a interrupção é registrada;
- a **retirada de consentimento** é prevista: o pesquisador pode solicitar a exclusão dos dados daquele código, e a ferramenta executa a exclusão de forma auditável;
- o participante recebe uma via ou cópia digital do termo.

> **Ponto de atenção:** consentimento em pesquisa com participantes que são pacientes do pesquisador exige cuidado redobrado com voluntariedade. Ver [§7.6](#76-vínculo-terapêutico-e-pesquisa).

### 7.3 Anonimização e LGPD

Respostas a um questionário de esquemas são **dados pessoais sensíveis referentes à saúde** (Lei nº 13.709/2018, art. 5º, II).

Para pesquisa, a base legal típica é o art. 11, II, "c" — realização de estudos por órgão de pesquisa, **garantida, sempre que possível, a anonimização** dos dados sensíveis. O art. 12 dispensa a aplicação da lei a dados verdadeiramente anonimizados.

**Distinção que precisa estar clara no projeto:**

| Conceito | O que é | Situação aqui |
|---|---|---|
| **Pseudonimização** | Dados ligados a um código, com chave de ligação guardada separadamente | É o que a ferramenta faz |
| **Anonimização** | Impossibilidade prática de reidentificação, sem chave | Só ocorre após destruição da chave |

Isso importa porque pseudonimização **não** é anonimização: enquanto existir a chave, os dados continuam sendo pessoais e as obrigações da LGPD seguem valendo. Chamar de "anonimizado" o que é apenas codificado é um erro comum e, numa dissertação, um erro verificável.

**Desenho adotado:**

- o banco da aplicação guarda apenas **código de participante** (ex.: `P001`), sem nome, e-mail, CPF, telefone ou IP;
- a **chave de ligação** (código ↔ pessoa) fica com o pesquisador, em meio separado, fora da aplicação e fora deste repositório;
- **nenhum campo de texto livre** é coletado, para evitar identificação acidental;
- ao final da pesquisa, conforme o protocolo aprovado, a chave é destruída — e só então os dados se tornam efetivamente anonimizados;
- prazos de guarda e de destruição seguem o que foi aprovado no CEP.

**Medidas técnicas mínimas:** criptografia em trânsito e em repouso, controle de acesso por perfil, registro de acesso, backup criptografado, ausência de telemetria e de serviços de terceiros que recebam respostas.

### 7.4 Direitos autorais e licenciamento

Tenho os dois livros em papel, comprados em loja, com comprovante. Isso é relevante e deve ser registrado — mas convém ser preciso sobre o que cada obra contém e sobre o que a posse de um exemplar permite.

**O que a posse do livro dá e o que não dá**

A Lei nº 9.610/98 (Lei de Direitos Autorais) prevê, no art. 46, II, a reprodução de um único exemplar para uso privado e não comercial, feita pelo próprio copista; e, no art. 46, III, a citação para fins de estudo, na medida justificada pelo fim. O que a lei não faz é transferir a titularidade da obra: comprar o livro dá acesso legítimo ao conteúdo, não licença para reproduzi-lo em um sistema que administra o instrumento a terceiros.

| Uso | Enquadramento |
|---|---|
| Ler, estudar, grifar, citar trechos na dissertação | Coberto (art. 46, III) |
| Transcrever itens para uso próprio, em um único exemplar | Coberto, com folga (art. 46, II) |
| Administrar os itens a participantes de uma pesquisa, via sistema | Uso do instrumento — é o que a licença do Instituto cobre |

**O que cada livro contém** — e aqui está o ponto que muda o plano:

| Obra | O que traz | O que não traz |
|---|---|---|
| *Terapia do Esquema* (Artmed, 2008; original de 2003) | O modelo teórico completo, a definição dos 18 esquemas (Quadro 1.1) e a discussão do YSQ | **Não contém os itens do YSQ-S3.** O YSQ-S3 é de 2005, posterior ao livro, e a obra não tem apêndice com o instrumento. |
| *Reinvente sua Vida* (1994) | O questionário de triagem de 22 itens e os testes de 10 itens por capítulo, completos | — |

Ou seja: para o protocolo **Lifetraps**, os itens estão em um livro que possuo legitimamente. Para o **YSQ-S3**, não estão — e não poderiam estar, porque a versão é posterior à obra.

**Consequência para o projeto**

- O banco de itens precisa registrar a **proveniência de cada instrumento**: obra e página, ou número e data da licença.
- O YSQ-S3 deve vir do **material licenciado do pesquisador** — na versão brasileira validada por Souza et al. (2020), não de uma transcrição de segunda mão.
- O uso em pesquisa é contemplado pelo Instituto, que inclusive solicita o envio dos achados ao final, mas continua exigindo a compra da licença. Não é uso livre por ser acadêmico.
- No Brasil, o **GAAPCC/PUCRS detém exclusividade** concedida por Young para traduzir, adaptar e validar o YSQ-S3, o YRAI, o YCI e o SMI.

**Recomendação prática, de baixo custo:** o pesquisador envia um e-mail ao Schema Therapy Institute descrevendo a pesquisa — uso, número estimado de participantes, instituição — e pedindo confirmação dos termos. O Instituto mantém esse canal aberto e pede os resultados ao final. Um e-mail assim custa minutos e produz um registro, que é exatamente o que falta se a questão aparecer na banca ou no CEP. Vale consultar também o jurídico da universidade.

| Item | Decisão |
|---|---|
| Origem dos itens — Lifetraps | Transcrição fiel do exemplar próprio de *Reinvente sua Vida*. |
| Origem dos itens — YSQ-S3 | Material licenciado adquirido pelo pesquisador. |
| Onde os itens ficam | Fora do controle de versão, carregados em runtime. |
| Publicação no repositório | Nenhuma. |
| Alteração dos itens | Nenhuma. Texto transcrito fielmente, com aviso de copyright. |
| **Anexo da dissertação** | A licença veda reproduzir os inventários em publicações. O apêndice não deve conter o YSQ-S3 completo sem autorização escrita. Descrever estrutura e fórmulas é possível; reproduzir os 90 itens, não. |
| Compartilhamento do código | Permitido; o banco de itens fica de fora. |

A distinção que sustenta o projeto: **descrever a estrutura e as fórmulas não reproduz o instrumento.** Um esquema tem cinco itens e seu escore é a média — isso é teoria publicada. Os itens em si são a parte protegida.

### 7.5 CFP e SATEPSI

A **Resolução CFP nº 31/2022** restringe o uso profissional de testes psicológicos a psicólogas e psicólogos e exige que aplicação, correção e interpretação sigam o manual técnico aprovado no SATEPSI. Usar instrumento não aprovado é falta ética — **salvo nos casos de pesquisa amparados pela legislação vigente e nas situações de ensino** (art. 12, parágrafo único).

É exatamente nessa exceção que este projeto se enquadra, e por isso três condições são indissociáveis:

1. a coleta ocorre **no âmbito de uma pesquisa aprovada por CEP**;
2. a aplicação e a interpretação são conduzidas pelo **psicólogo pesquisador**, com registro ativo;
3. a ferramenta **não emite diagnóstico, laudo ou parecer** — apenas calcula e exporta escores. O laudo é redigido pelo psicólogo, integrando os resultados à anamnese e ao prontuário.

Se qualquer uma dessas condições cair, o enquadramento cai junto.

### 7.6 Vínculo terapêutico e pesquisa

Dois pontos que precisam constar do protocolo e ser levados ao CEP, porque são reais e não se resolvem sozinhos:

**a) Participantes que são pacientes do pesquisador.**
Convite para pesquisa feito por quem conduz a terapia pode comprometer a voluntariedade do consentimento — o participante pode sentir que recusar afeta o atendimento. Mitigações usuais: convite por terceiro, explicitação no TCLE de que a recusa não tem qualquer consequência no cuidado, e registro de que a coleta é independente do tratamento.

**b) Meu papel como paciente e desenvolvedor.**
Sou paciente do pesquisador e construo a ferramenta da pesquisa dele. Isso deve ser declarado ao CEP. As salvaguardas que adoto: não participo da coleta, não acesso dados identificáveis, não participo da análise e não influencio o desenho do estudo. Se eu vier a ser participante da pesquisa, essa condição precisa ser declarada e tratada no protocolo.

---

## 8. Escopo

### 8.1 O que a ferramenta faz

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

### 8.2 O que a ferramenta não faz

- Não emite diagnóstico, laudo ou parecer.
- Não produz documento clínico. A saída é uma tabela de escores.
- Não interpreta resultados por conta própria — não gera texto conclusivo.
- Não usa IA para interpretar respostas.
- Não coleta nome, e-mail, CPF, telefone ou IP.
- Não envia dados para serviços de terceiros.
- Não permite edição silenciosa de registros já submetidos.
- Não publica nem distribui os itens do instrumento.
- Não inventa normas populacionais que não existem.

### 8.3 Configuração por coleta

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

```mermaid
flowchart LR
    C["Configuração da coleta<br/>dois protocolos · versões · ordem · modelo"]
    C --> A["Braço A<br/>YSQ → Lifetraps"]
    C --> B["Braço B<br/>Lifetraps → YSQ"]
    A --> S["Sessão montada<br/>apenas os blocos previstos"]
    B --> S
```

A sessão apresenta **apenas** os blocos previstos. Item fora da configuração não aparece; protocolo não habilitado não roda; e a configuração aplicada é gravada nos metadados de cada sessão.

> **Custo de resposta:** YSQ-S3 (90 itens) + triagem (22 afirmações × 2 tempos = 44 respostas) = 134 respostas. Com testes de capítulo, some 10 por armadilha. Isso entra no TCLE e no método.

---

## 9. Requisitos

### Funcionais

| ID | Requisito |
|---|---|
| RF-01 | Configurar coleta com CAAE, versão do TCLE e versão do instrumento |
| RF-02 | Apresentar TCLE e registrar consentimento com versão e timestamp |
| RF-03 | Gerar código de participante sem dado identificável |
| RF-04 | Aplicar os 90 itens com progresso e retomada |
| RF-05 | Registrar item em branco explicitamente, sem imputação silenciosa |
| RF-06 | Calcular `S_s`, `M_s`, `C_s` e `D_d` conforme a §5 |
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

### Não funcionais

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

## 10. Arquitetura

### 10.1 Como o participante responde

A primeira decisão não é técnica, é metodológica: **como o participante responde**.

| Modelo | Como funciona | Vantagens | Custos |
|---|---|---|---|
| **A — Aplicação assistida** | Pesquisador entrega um dispositivo; a ferramenta roda localmente | Sem exposição na internet; controle total do ambiente; menor risco de segurança | Exige presença física; logística de dispositivo |
| **B — Aplicação remota** | Participante recebe link/código de uso único e responde de onde estiver | Alcance; conveniência; aderência | Superfície de exposição; necessidade de hospedagem segura; controle de ambiente menor |

A escolha deve ser feita com o pesquisador e registrada no método. A recomendação inicial é o **modelo A** para a primeira coleta: reduz risco jurídico e de segurança, e a literatura sobre equivalência digital/papel não exige aplicação remota.

### 10.2 Topologia de execução

A aplicação roda em **Docker Compose**. O **Postgres é externo ao compose** — já existe e é compartilhado, e a aplicação se conecta a ele pela rede.

```mermaid
flowchart LR
    subgraph compose["Docker Compose"]
        APP["app<br/>interface · motor de escore · gestão da coleta · auditoria · exportação"]
        ITENS[("itens/<br/>volume somente leitura")]
        APP --- ITENS
    end

    PG[("Postgres<br/>já existente, fora do compose")]

    APP -- "TLS se não estiver no mesmo host" --> PG
```

O banco de itens **não** fica no Postgres compartilhado: ele é um arquivo licenciado, montado como volume somente-leitura no contêiner da aplicação. Isso mantém os itens fora do banco e fora do controle de versão.

### 10.3 Como a aplicação alcança o Postgres

Três formas, em ordem de preferência:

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

### 10.4 Requisitos de segurança da conexão

| Requisito | Motivo |
|---|---|
| TLS com verificação de certificado (`sslmode=verify-full`) quando o banco não está no mesmo host | Dados de saúde em trânsito |
| Postgres sem exposição pública — nunca com `5432` aberto para a internet | Superfície de ataque |
| Credenciais fora do compose e do repositório, via `.env` ignorado ou *secrets* | Vazamento acidental |
| Usuário de banco com privilégio mínimo, restrito ao schema da aplicação | Contenção de dano |
| Volume do Postgres em disco criptografado (FileVault ou equivalente) | Criptografia em repouso |
| Backup por `pg_dump` criptografado, com teste de restauração | Perda de dados |

O detalhamento está em `docs/04-conformidade/seguranca.md`.

### 10.5 Decisões estruturais

1. **O banco de itens é dado, não código.** Carregado de arquivo licenciado, com identificador de versão. Trocar de instrumento não exige alterar o motor.
2. **As regras de escore são declarativas.** Cada regra declara fórmula, fonte e versão. O motor executa regras; não as contém hardcoded.
3. **Anonimização na origem.** Não existe campo de nome no modelo de dados. Se não existe, não vaza.

### 10.6 Stack e padrão de código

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

O framework web ainda não está decidido, e isso não bloqueia nada: o domínio não depende dele. A estrutura de diretórios, os casos de uso, a estratégia de testes e os anti-padrões estão em [`docs/05-tecnico/arquitetura.md`](docs/05-tecnico/arquitetura.md).

---

## 11. Etapas

| Etapa | Entrega | Estado |
|---|---|---|
| **0 — Fundação** | Este README, referências, arquitetura, segurança da infraestrutura | Em andamento |
| **1 — Regras de negócio** | Fórmulas, casos-limite, dados ausentes, matriz de rastreabilidade | Próxima |
| **2 — Alinhamento com o protocolo** | Instrumento, TCLE e versões conferidos contra o projeto aprovado no CEP | Planejada |
| **3 — Modelo de dados** | Esquema de dados, versionamento de instrumento e de resultado | Planejada |
| **4 — Motor de escore** | Cálculo com testes sobre dados sintéticos | Planejada |
| **5 — Fluxo de coleta** | TCLE, código de participante, aplicação, exportação | Planejada |
| **6 — Piloto** | Aplicação com dados sintéticos e revisão do pesquisador | Planejada |
| **7 — Coleta** | Uso real, somente após parecer favorável do CEP | Planejada |

A ordem importa: cada etapa só começa quando a anterior está documentada. O valor do projeto está na explicitude, não na velocidade.

---

## 12. Documentação planejada

```
docs/
├─ 01-dominio/
│  ├─ modelo-teorico.md          # EIDs, domínios, necessidades, modos
│  ├─ instrumentos.md            # YSQ-S3, Lifetraps e os demais
│  └─ glossario.md               # termos, siglas e notação                    ✅
├─ 02-regras-de-negocio/
│  ├─ pontuacao-ysq.md           # fórmulas, arredondamento, dados ausentes
│  ├─ pontuacao-lifetraps.md
│  ├─ niveis-e-cortes.md         # origem de cada limiar
│  ├─ configuracao-de-sessao.md  # protocolos, ordem, tempos, modelo
│  └─ matriz-rastreabilidade.md  # regra → fonte → versão
├─ 03-pesquisa/
│  ├─ protocolo.md               # resumo do protocolo aprovado (sem dados)
│  ├─ tcle.md                    # versões do termo e histórico
│  ├─ dicionario-de-dados.md     # uma entrada por coluna exportada
│  ├─ decisoes-metodologicas.md  # imputação, exclusão, modalidade
│  └─ plano-de-analise.md        # análises separadas por instrumento, braço
├─ 04-conformidade/
│  ├─ cep.md                     # CAAE, pareceres, emendas
│  ├─ licenciamento.md           # compra e termos da licença
│  └─ seguranca.md               # criptografia, acesso, backup, incidentes  ✅
└─ 05-tecnico/
   ├─ arquitetura.md             # camadas, casos de uso, testes, stack        ✅
   └─ modelo-de-dados.md         # schema, versionamento, migrações
```

`✅` = documento já escrito.

---

## 13. Riscos

| Risco | Impacto | Mitigação |
|---|---|---|
| **Coleta antes da aprovação do CEP** | Alto — invalida a pesquisa | Modo demonstração obrigatório até o parecer; bloqueio explícito |
| **Reidentificação de participante** | Alto — dano e violação de LGPD | Sem PII no banco; sem texto livre; chave fora da aplicação; k-anonimato na exportação publicada |
| **Chamar de "anonimizado" o que é pseudonimizado** | Alto — erro metodológico e jurídico | Terminologia correta na documentação e na dissertação; destruição da chave ao final |
| **Reprodução dos itens no apêndice da dissertação** | Alto — violação de direito autoral | Apêndice descreve estrutura e fórmulas; instrumento completo só com autorização escrita |
| **Perda de dados** | Alto — inviabiliza a análise | Backup criptografado, teste de restauração, exportação periódica |
| **Divergência entre versões de coleta** | Médio — comparação inválida | Versionamento de instrumento e algoritmo em cada registro |
| **Vazamento por serviço de terceiros** | Alto — LGPD e dano | Sem telemetria; sem analytics; hospedagem controlada |
| **Comprometimento da voluntariedade** | Médio — vício de consentimento | Convite por terceiro; TCLE explícito; declaração ao CEP |
| **Efeito de ordem não controlado** | Médio — viés de instrumento | Dois braços contrabalanceados; braço registrado e incluído na análise |
| **Análise conjunta dos dois instrumentos** | Alto — conclusão inválida | Exportação em grupos separados; proibição de índice combinado |
| **Custo de resposta subestimado** | Médio — fadiga e abandono | 134 respostas declaradas no TCLE e no método; pausa e retomada |
| **Interpretação além do que o dado permite** | Médio — conclusão inválida | Limiares documentados; sem normas inventadas; linguagem conservadora |

---

## 14. Referências

### Obras fundadoras

- YOUNG, J. E. *Cognitive Therapy for Personality Disorders: A Schema-Focused Approach*. Sarasota: Professional Resource Exchange, 1990.
- YOUNG, J. E.; KLOSKO, J. S. *Reinventing Your Life: The Breakthrough Program to End Negative Behavior and Feel Great Again*. New York: Plume, 1994.
- YOUNG, J. E.; KLOSKO, J. S.; WEISHAAR, M. E. *Schema Therapy: A Practitioner's Guide*. New York: Guilford Press, 2003. [Ed. brasileira: *Terapia do Esquema: Guia de Técnicas Cognitivo-Comportamentais Inovadoras*. Porto Alegre: Artmed, 2008.]

### Instrumentos

- YOUNG, J. E.; BROWN, G. *Young Schema Questionnaire – Short Form 3 (YSQ-S3)*. New York: Schema Therapy Institute, 2005.
- YOUNG, J. E.; ARNTZ, A.; ATKINSON, T.; LOBBESTAEL, J.; WEISHAAR, M. E.; VAN VREESWIJK, M. F. *Schema Mode Inventory (SMI)*. New York: Schema Therapy Institute, 2007.
- SCHEMA THERAPY INSTITUTE. *Permission to Use or Translate*; *Schema Inventories Order Page*; *Licensing Agreements*. Disponível em: <https://www.schematherapy.com/id34.htm> e <https://www.schematherapy.org/>.

### Psicometria do YSQ

- SCHMIDT, N. B.; JOINER, T. E.; YOUNG, J. E.; TELCH, M. J. The Schema Questionnaire: investigation of psychometric properties and the hierarchical structure of a measure of maladaptive schemas. *Cognitive Therapy and Research*, v. 19, n. 3, p. 295–321, 1995.
- RIJKEBOER, M. M.; VAN DEN BERGH, H.; VAN DEN BOUT, J. Stability and discriminative power of the Young Schema-Questionnaire in a Dutch clinical versus non-clinical population. *Journal of Behavior Therapy and Experimental Psychiatry*, v. 36, n. 2, p. 129–144, 2005.
- RIJKEBOER, M. M. Validation of the Young Schema Questionnaire. In: VAN VREESWIJK, M.; BROERSEN, J.; NADORT, M. (org.). *The Wiley-Blackwell Handbook of Schema Therapy*. Chichester: Wiley, 2012.
- BACH, B.; LOCKWOOD, G.; YOUNG, J. E. A new look at the schema therapy model: organization and role of early maladaptive schemas. *Cognitive Behaviour Therapy*, v. 47, n. 4, p. 328–349, 2018.
- YALCIN, O. et al. The YSQ-R: predictive validity and comparison to the short and long form Young Schema Questionnaire. *International Journal of Environmental Research and Public Health*, v. 20, n. 3, art. 1778, 2023. DOI: 10.3390/ijerph20031778.
- *The Young Schema Questionnaire Short Form 3 (YSQ-S3): psychometric properties of the Italian version*. Anales de Psicología. [Validação italiana que sustenta o modelo de quatro domínios; ω de McDonald ≈ 0,70–0,89 e ICC ≈ 0,76–0,94.]

### Adaptação brasileira

- SOUZA, L. H.; DAMASCENO, E. S.; OLIVEIRA, M. S. Adaptação brasileira do Questionário de Esquemas de Young – Versão Breve (YSQ-S3). *Avaliação Psicológica*, v. 19, n. 4, p. 451–460, 2020. DOI: 10.15689/ap.2020.1904.17377.11.
- SOUZA, L. H. Evidence of validity for the Brazilian version of the Young Schema Questionnaire – Short Form (YSQ-S3). *Trends in Psychology*, 2021. DOI: 10.1007/s43076-021-00104-z.
- FERRONATO et al. Comparação entre coleta on-line e em papel do YSQ-S3. 2023.
- SOUZA, L. H. et al. Terapia do esquema de Jeffrey Young: instrumentos de avaliação de esquemas, modos e estilos parentais no Brasil. *Revista Brasileira de Terapia Comportamental e Cognitiva*, v. 21, 2025.

### Eficácia clínica

- GIESEN-BLOO, J. et al. Outpatient psychotherapy for borderline personality disorder: randomized trial of schema-focused therapy vs transference-focused psychotherapy. *Archives of General Psychiatry*, v. 63, n. 6, p. 649–658, 2006.
- BAMELIS, L. L. M.; EVERS, S. M. A. A.; SPINHOVEN, P.; ARNTZ, A. Results of a multicenter randomized controlled trial of the clinical effectiveness of schema therapy for personality disorders. *American Journal of Psychiatry*, v. 171, n. 3, p. 305–322, 2014.
- OUD, M. et al. Specialized psychotherapies for adults with borderline personality disorder: a systematic review and meta-analysis. *Australian & New Zealand Journal of Psychiatry*, v. 52, n. 10, p. 949–961, 2018.
- The efficacy of schema therapy for personality disorders: a systematic review and meta-analysis. *Nordic Journal of Psychiatry*, 2023. DOI: 10.1080/08039488.2023.2228304.

### Regulação, ética em pesquisa e proteção de dados

- BRASIL. *Lei nº 4.119, de 27 de agosto de 1962*. Dispõe sobre os cursos de formação em Psicologia e regulamenta a profissão de psicólogo.
- BRASIL. *Lei nº 13.709, de 14 de agosto de 2018* (LGPD). Dispõe sobre o tratamento de dados pessoais.
- CONSELHO FEDERAL DE PSICOLOGIA. *Resolução nº 31, de 15 de dezembro de 2022*. Estabelece diretrizes para a Avaliação Psicológica e regulamenta o SATEPSI.
- CONSELHO NACIONAL DE SAÚDE. *Resolução nº 466, de 12 de dezembro de 2012*. Diretrizes e normas regulamentadoras de pesquisas envolvendo seres humanos.
- CONSELHO NACIONAL DE SAÚDE. *Resolução nº 510, de 7 de abril de 2016*. Disposições sobre ética em pesquisa nas Ciências Humanas e Sociais.

---

## 15. Aviso

Este repositório documenta uma ferramenta de apoio a uma pesquisa de mestrado. Não é um produto, não é um serviço e não substitui avaliação psicológica.

A ferramenta não emite diagnóstico e **não produz laudo**. Ela aplica o instrumento e calcula os escores. A interpretação, a integração com a anamnese e a redação do laudo são atos do psicólogo pesquisador, no âmbito de pesquisa aprovada por Comitê de Ética em Pesquisa.

Os dados dos participantes são pseudonimizados na origem, tratados conforme a LGPD e destinados exclusivamente à análise da dissertação.

Os instrumentos de Terapia do Esquema são protegidos por direitos autorais de Jeffrey E. Young. Este repositório descreve estrutura e fórmulas — não contém itens. O banco de itens utilizado registra a proveniência de cada instrumento: os lifetraps vêm do exemplar próprio de *Reinvente sua Vida*; o YSQ-S3 vem do material licenciado adquirido pelo pesquisador.
