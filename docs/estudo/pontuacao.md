# Modelo de pontuação e índices

Esta seção é o núcleo técnico do projeto e a base do documento de regras de negócio a ser produzido.

## Notação

| Símbolo | Significado |
|---|---|
| `x_i` | Resposta ao item `i`, em `{1, 2, 3, 4, 5, 6}` |
| `I_s` | Conjunto de itens da subescala do esquema `s` (5 itens no YSQ-S3) |
| `S_s` | Escore bruto (soma) do esquema `s` |
| `M_s` | Escore médio do esquema `s` |
| `C_s` | Contagem de itens com escore extremo no esquema `s` |
| `d` | Domínio de esquemas |
| `D_d` | Escore do domínio `d` |

## Fórmulas — YSQ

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

## Indicadores de ativação

Dois critérios independentes, ambos com lastro na literatura:

| Indicador | Regra | Origem |
|---|---|---|
| **Ativação clínica por média** | `M_s ≥ 4,0` | Prática consolidada nos estudos do YSQ-L3/YSQ-S3 |
| **Relevância clínica por itens extremos** | `C_s ≥ 3` | Young, Klosko & Weishaar (2003, p. 75) |

O segundo critério merece destaque: Young e colaboradores observaram clinicamente que, quando um paciente pontua 5 ou 6 em **três ou mais itens** de um mesmo esquema, esse esquema costuma ser relevante e digno de exploração — mesmo que a média fique abaixo de 4. Isso ocorre porque a média dilui escores muito altos em um conjunto de itens moderados.

A ferramenta deve calcular e exportar os dois indicadores **separadamente**, e não colapsá-los em um único "esquema ativo". São informações distintas: intensidade média vs. presença de conteúdo extremo. Se a pesquisa usar apenas um deles como variável, essa escolha deve estar justificada no método.

> **Limite de escopo:** os indicadores são **resultados de cálculo**, não conclusões clínicas. A ferramenta informa "média ≥ 4,0" e "3 itens com escore 5 ou 6". Dizer o que isso significa para aquele paciente é leitura do psicólogo, feita sobre a anamnese e o prontuário.

## Escores por domínio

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

## Protocolo Lifetraps (*Reinvente sua Vida*)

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

## Índices e níveis de intensidade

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

## Dados ausentes

Regra provisória, a ser confirmada no protocolo de pesquisa:

- item não respondido é **registrado e sinalizado**; nunca imputado de forma silenciosa;
- até 15% de itens ausentes por subescala → imputação **explícita** pela média dos itens respondidos da mesma subescala, com a decisão registrada no registro do participante (prática adotada na literatura de normatização do YSQ);
- acima de 15% → subescala **não calculada**, com resultado parcial e sem indicação de ativação para essa subescala.

> **Atenção metodológica:** qualquer imputação é uma decisão analítica e precisa estar descrita no método da dissertação. A ferramenta registra a decisão; ela não decide sozinha.
