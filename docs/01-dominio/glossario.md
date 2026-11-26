# Glossário

Termos, siglas e notação usados no **schema-check**. O objetivo é que pesquisador, desenvolvedor, membro do CEP e banca encontrem o mesmo significado para a mesma palavra em todos os documentos.

> **Regra de manutenção:** todo termo ou sigla nova entra aqui na mesma alteração que a introduz. Na primeira ocorrência em qualquer documento, a sigla é expandida; depois, usa-se só a sigla.

**Convenções**

- Definições curtas, com fonte quando o termo é técnico ou normativo.
- "→" aponta para um termo relacionado.
- Nomes em inglês aparecem quando são o nome oficial do instrumento ou da técnica.
- Quando não há fonte publicada, o termo é marcado como **hipótese do projeto**.

---

## 1. Termos que se confundem

| Termo | Sentidos | Como usar |
|---|---|---|
| **Protocolo** | (a) instrumento clínico (YSQ, Lifetraps); (b) protocolo de pesquisa aprovado no CEP; (c) `Protocol` de tipagem no código | Qualificar: "protocolo clínico", "protocolo de pesquisa", "protocolo de tipagem" |
| **Aplicação** | (a) ato de aplicar o instrumento; (b) software | "aplicação do instrumento" vs. "aplicação web" |
| **Domínio** | (a) agrupamento de esquemas; (b) camada de software (`domain/`); (c) domínio de internet | "domínio de esquemas" vs. "camada de domínio" |
| **Instrumento** | questionário licenciado (YSQ, Lifetraps) | Não confundir com a ferramenta (software) |
| **Ferramenta** | o schema-check | "a ferramenta" = o software |
| **Sessão** | uma administração do instrumento a um participante | Não confundir com sessão de psicoterapia |
| **Coleta** | o estudo ou evento de coleta como um todo | "a coleta" = o conjunto; "a sessão" = o participante |
| **Esquema** | EID, o construto clínico | Não confundir com esquema de banco de dados |
| **Modo** | modo esquemático, estado momentâneo | Não confundir com modo de operação do software |
| **Escore** | resultado numérico calculado | "pontuação" é sinônimo; "índice" é escore derivado; "nível" é faixa descritiva |
| **Braço** | grupo de contrabalanceamento | Não confundir com ramo de código |

---

## 2. Siglas e acrônimos

| Sigla | Expansão | Uso no projeto |
|---|---|---|
| **ANPD** | Autoridade Nacional de Proteção de Dados | Autoridade competente da LGPD |
| **CA** | Certificate Authority (Autoridade Certificadora) | Certificado que assina o TLS do Postgres |
| **CAAE** | Certificado de Apresentação para Apreciação Ética | Identifica a pesquisa na Plataforma Brasil |
| **CEP** | Comitê de Ética em Pesquisa | Aprova a pesquisa com seres humanos |
| **CFP** | Conselho Federal de Psicologia | Edita a Resolução nº 31/2022 e mantém o SATEPSI |
| **CLI** | Command-Line Interface | Interface de terminal do pesquisador, feita em Rich |
| **CNS** | Conselho Nacional de Saúde | Edita as Resoluções nº 466/2012 e nº 510/2016 |
| **CONEP** | Comissão Nacional de Ética em Pesquisa | Instância nacional do sistema CEP/CONEP |
| **CPF** | Cadastro de Pessoas Físicas | Exemplo de dado identificável que a ferramenta não coleta |
| **CSV** | Comma-Separated Values | Formato de exportação tabular |
| **DDD** | Domain-Driven Design | Base conceitual do Cosmic Python |
| **DOI** | Digital Object Identifier | Identificador de artigos nas referências |
| **E2E** | End-to-end | Marcador dos testes de fluxo completo |
| **ECR** | Ensaio Clínico Randomizado | Desenho dos estudos de eficácia citados |
| **EID** | Esquema Inicial Desadaptativo | Construto central da Terapia do Esquema |
| **GAAPCC** | Grupo de Avaliação e Atendimento em Psicoterapia Cognitivo-Comportamental | Grupo da PUCRS que adaptou o YSQ-S3 ao Brasil |
| **HTTP** | Hypertext Transfer Protocol | Protocolo da aplicação web |
| **IA** | Inteligência Artificial | Explicitamente fora do escopo de interpretação |
| **ICC** | Intraclass Correlation Coefficient | Coeficiente de correlação intraclasse |
| **IP** | Internet Protocol | Endereço de rede; não é coletado dos participantes |
| **JSON** | JavaScript Object Notation | Formato de exportação e de configuração |
| **LGPD** | Lei Geral de Proteção de Dados Pessoais | Lei nº 13.709/2018 |
| **LUKS** | Linux Unified Key Setup | Criptografia de volume em servidor Linux |
| **ORM** | Object-Relational Mapping | SQLAlchemy, na camada de adapters |
| **PII** | Personally Identifiable Information | Dado pessoal identificável; ausente do banco por desenho |
| **PT-BR** | Português do Brasil | Idioma da documentação e da versão validada |
| **PUCRS** | Pontifícia Universidade Católica do Rio Grande do Sul | Instituição do GAAPCC |
| **RF** | Requisito Funcional | O que a ferramenta faz |
| **RNF** | Requisito Não Funcional | Como a ferramenta se comporta |
| **RR** | Risco Relativo | Medida de efeito citada em Giesen-Bloo et al. (2006) |
| **SAN** | Subject Alternative Name | Campo do certificado que lista o nome ou IP do servidor |
| **SATEPSI** | Sistema de Avaliação de Testes Psicológicos | Lista os testes aprovados pelo CFP |
| **SMD** | Standardized Mean Difference | Diferença média padronizada |
| **SMI** | Schema Mode Inventory | Inventário de modos esquemáticos |
| **SQL** | Structured Query Language | Linguagem do Postgres |
| **SPSS** | Statistical Package for the Social Sciences | Software de análise estatística |
| **ST** | Schema Therapy | Terapia do Esquema |
| **TCLE** | Termo de Consentimento Livre e Esclarecido | Base da participação na pesquisa |
| **TEPT** | Transtorno de Estresse Pós-Traumático | População clínica citada na validade preditiva |
| **TFP** | Transference-Focused Psychotherapy | Psicoterapia focada na transferência |
| **TLS** | Transport Layer Security | Criptografia em trânsito |
| **TPB** | Transtorno de Personalidade Borderline | Principal indicação estudada da ST |
| **TUI** | Terminal User Interface | Interface de terminal para o participante; fora do escopo atual |
| **UoW** | Unit of Work | Unidade de trabalho, uma transação por caso de uso |
| **URL** | Uniform Resource Locator | Endereço de conexão |
| **UUID** | Universally Unique Identifier | Identificador técnico de coleta ou registro |
| **VO** | Value Object | Objeto de valor, imutável e comparado por valor |
| **WCAG** | Web Content Accessibility Guidelines | Diretrizes de acessibilidade; meta 2.1 AA |
| **YCI** | Young Compensation Inventory | Inventário de compensação |
| **YPI** | Young Parenting Inventory | Inventário de estilos parentais |
| **YRAI** | Young–Rygh Avoidance Inventory | Inventário de evitação |
| **YSQ** | Young Schema Questionnaire | Questionário de Esquemas de Young |
| **YSQ-L3** | Young Schema Questionnaire – Long Form 3 | Forma longa, 232 itens |
| **YSQ-R** | Young Schema Questionnaire – Revised | Versão derivada por Rasch, 116 itens |
| **YSQ-S3** | Young Schema Questionnaire – Short Form 3 | Forma breve, 90 itens |

---

## 3. Conceitos clínicos

| Termo | Definição |
|---|---|
| **Ativação** | Grau em que um esquema é mobilizado por um evento ou contexto. Não é diagnóstico. |
| **Ativação clínica** | Leitura operacional de que a média do esquema atingiu `≥ 4,0` na escala 1–6. Convenção da literatura internacional, não norma brasileira validada. |
| **Carga esquemática global** | Média das médias dos 18 esquemas. Descritiva e comparável apenas dentro da mesma amostra. |
| **Contagem de esquemas ativos** | Número de esquemas que atingem um dos critérios de ativação. Descritiva, sem pretensão normativa. |
| **Crença central** | Convicção profunda sobre si, os outros e o mundo; no modelo, os EIDs são sua expressão mais estável. |
| **Domínio de esquemas** | Agrupamento de esquemas por necessidade emocional não atendida. O projeto suporta o recorte de 5 (Young et al., 2003) e o de 4 (Bach et al., 2018). |
| **EID** | Esquema Inicial Desadaptativo: padrão amplo e estável de memórias, emoções, cognições e sensações corporais sobre si e os relacionamentos, formado na infância e adolescência. |
| **Estratégia de enfrentamento** | Forma como a pessoa responde à ativação de um esquema: rendição, evitação ou hipercompensação. |
| **Evitação** | Enfrentamento que impede a ativação do esquema, por afastamento de situações ou de emoções. |
| **Faixa descritiva** | Intervalo de escore usado apenas para leitura, sem rótulo clínico. As faixas intermediárias do projeto são hipótese de leitura. |
| **Hipercompensação** | Enfrentamento que tenta neutralizar o esquema fazendo o oposto dele. |
| **Interpretation Grid** | Grade oficial de interpretação do YSQ-L3, material licenciado. Não é reproduzida no projeto. |
| **Item extremo** | Item respondido com 5 ou 6. A contagem desses itens é um dos indicadores de ativação. |
| **Lifetrap** | "Armadilha da vida": conceito de *Reinvente sua Vida* (Young & Klosko, 1994), derivado dos esquemas. São 11. |
| **Modo esquemático** | Estado momentâneo que combina esquemas ativados e estratégias de enfrentamento. |
| **Necessidades emocionais básicas** | Cinco necessidades postuladas por Young: vínculo seguro; autonomia, competência e identidade; liberdade para expressar necessidades e emoções; espontaneidade e brincadeira; limites realistas e autocontrole. |
| **Ordenação descritiva** | Lista dos esquemas por intensidade, com marcação dos que atingem os limiares. Não é perfil interpretado. |
| **Ponto de corte** | Valor a partir do qual se faz uma leitura binária. O único com lastro claro é `M_s ≥ 4,0`; a contagem `C_s ≥ 3` vem de Young et al. (2003, p. 75). |
| **Rendição** | Enfrentamento que aceita o esquema e age de acordo com ele. |
| **Resposta de enfrentamento** | → Estratégia de enfrentamento. |
| **Temperamento** | Disposição inata que interage com experiências precoces na formação dos esquemas. |
| **Terapia do Esquema (ST)** | Abordagem de Young que integra técnicas cognitivo-comportamentais, de apego e psicodinâmicas para tratar esquemas e modos. |
| **Teste de capítulo** | Questionário de 10 itens que acompanha cada capítulo de *Reinvente sua Vida*, com faixa de 10 a 60. |
| **Triagem** | Questionário de 22 afirmações de *Reinvente sua Vida*, respondido para a infância e para os últimos seis meses. |

---

## 4. Os 18 esquemas

| Esquema | Domínio (5 domínios) | Definição em uma linha |
|---|---|---|
| **Privação Emocional** | Desconexão e Rejeição | Expectativa de que o desejo de cuidado, empatia e afeto não será atendido. |
| **Abandono/Instabilidade** | Desconexão e Rejeição | Expectativa de que vínculos importantes serão perdidos ou se tornarão instáveis. |
| **Desconfiança/Abuso** | Desconexão e Rejeição | Expectativa de que os outros irão machucar, enganar, humilhar ou usar. |
| **Isolamento Social/Alienação** | Desconexão e Rejeição | Sensação de não pertencer, de ser diferente ou excluído do grupo. |
| **Defectividade/Vergonha** | Desconexão e Rejeição | Sensação de ser defeituoso, indesejado ou inferior, com medo de exposição. |
| **Dependência/Incompetência** | Autonomia e Desempenho Prejudicados | Crença de que não se consegue lidar sozinho com as demandas cotidianas. |
| **Vulnerabilidade ao Dano ou Doença** | Autonomia e Desempenho Prejudicados | Medo desproporcional de que uma catástrofe iminente aconteça. |
| **Emaranhamento/Self subdesenvolvido** | Autonomia e Desempenho Prejudicados | Envolvimento excessivo com outros, com identidade própria pouco desenvolvida. |
| **Fracasso** | Autonomia e Desempenho Prejudicados | Crença de que se é inadequado ou fracassado nas áreas valorizadas. |
| **Arrogo/Grandiosidade** | Limites Prejudicados | Senso de superioridade, de merecer privilégios e de não estar sujeito às regras. |
| **Autocontrole/Autodisciplina Insuficientes** | Limites Prejudicados | Dificuldade em tolerar frustração e em sustentar metas e limites. |
| **Subjugação** | Orientação para o Outro | Submissão excessiva às necessidades e opiniões dos outros para evitar conflito. |
| **Autossacrifício** | Orientação para o Outro | Foco excessivo em atender necessidades alheias, em detrimento das próprias. |
| **Busca de Aprovação/Reconhecimento** | Orientação para o Outro | Necessidade excessiva de aprovação, admiração ou reconhecimento. |
| **Negatividade/Pessimismo** | Supervigilância e Inibição | Foco desproporcional nos aspectos negativos e na expectativa de erro. |
| **Inibição Emocional** | Supervigilância e Inibição | Inibição da expressão de emoções, necessidades e impulsos. |
| **Padrões Inflexíveis/Hipercriticidade** | Supervigilância e Inibição | Padrões rígidos e crítica excessiva a si e aos outros. |
| **Postura Punitiva** | Supervigilância e Inibição | Tendência a punir a si e aos outros por erros. |

> No modelo de 4 domínios (Bach et al., 2018), oito esquemas mudam de domínio e dois domínios deixam de existir. Ver README §5.4.

---

## 5. As 11 armadilhas

| Armadilha | Área | Esquema homônimo | Definição em uma linha |
|---|---|---|---|
| **Abandono** | Segurança básica | Abandono/Instabilidade | Medo de que pessoas próximas vão embora; instabilidade nos vínculos. |
| **Desconfiança e Abuso** | Segurança básica | Desconfiança/Abuso | Expectativa de traição, abuso ou humilhação. |
| **Privação Emocional** | Conexão com os outros | Privação Emocional | Sensação de que ninguém atenderá às necessidades afetivas. |
| **Exclusão Social** | Conexão com os outros | Isolamento Social/Alienação | Sensação de não pertencer a grupos ou à comunidade. |
| **Defectividade** | Autoestima | Defectividade/Vergonha | Vergonha de si, sensação de ser defeituoso. |
| **Fracasso** | Autoestima | Fracasso | Sensação de ser um fracasso ou de não conseguir. |
| **Dependência** | Autonomia | Dependência/Incompetência | Dificuldade de funcionar sem apoio constante. |
| **Vulnerabilidade** | Autonomia | Vulnerabilidade ao Dano ou Doença | Medo de catástrofe, doença ou perda. |
| **Subjugação** | Expressão de si | Subjugação | Submissão às vontades alheias. |
| **Padrões Inflexíveis** | Expressão de si | Padrões Inflexíveis/Hipercriticidade | Exigência e crítica constantes. |
| **Arrogo** | Limites realistas | Arrogo/Grandiosidade | Superioridade e direito a privilégios. |

> Sete esquemas não têm armadilha homônima: Emaranhamento/Self subdesenvolvido, Autocontrole/Autodisciplina Insuficientes, Autossacrifício, Busca de Aprovação/Reconhecimento, Negatividade/Pessimismo, Inibição Emocional e Postura Punitiva.

---

## 6. Pesquisa, ética e proteção de dados

| Termo | Definição |
|---|---|
| **Alocação** | Designação do participante a um braço. É definida no protocolo; a ferramenta registra, não sorteia. |
| **Anonimização** | Processo que torna a reidentificação praticamente impossível. Só se completa com a destruição da chave de ligação. |
| **Braço** | Grupo de uma coleta com a mesma configuração. Aqui: A (YSQ → Lifetraps) e B (Lifetraps → YSQ). |
| **CAAE** | Certificado de Apresentação para Apreciação Ética, que identifica a pesquisa na Plataforma Brasil. |
| **CEP** | Comitê de Ética em Pesquisa credenciado, que avalia e aprova o protocolo. |
| **Coleta** | O estudo ou o evento de coleta como um todo: CAAE, TCLE, protocolos, braços e participantes. |
| **Consentimento** | Manifestação livre, informada e esclarecida de concordância em participar. |
| **Contrabalanceamento** | Distribuição das ordens de aplicação entre os participantes, para separar efeito de instrumento de efeito de ordem. |
| **Custo de resposta** | Número de respostas exigidas do participante. Aqui: 90 + 44 = 134 respostas. |
| **Dado pessoal** | Informação relacionada a pessoa natural identificada ou identificável (LGPD, art. 5º, I). |
| **Dado sensível** | Dado pessoal sobre saúde, entre outros (LGPD, art. 5º, II). Respostas a um questionário de esquemas entram aqui. |
| **Destruição da chave** | Eliminação do vínculo entre código de participante e pessoa, ao final da pesquisa, conforme o protocolo. |
| **Efeito de ordem** | Influência da posição de um instrumento na resposta ao seguinte: fadiga, priming, aprendizagem. |
| **Emenda** | Alteração do protocolo aprovado, submetida ao CEP antes de entrar em uso. |
| **Guarda** | Período e forma de armazenamento dos dados, definidos no protocolo aprovado. |
| **k-anonimato** | Propriedade em que cada registro é indistinguível de pelo menos `k − 1` outros. Usado na exportação publicada. |
| **Parecer** | Manifestação do CEP sobre o protocolo. Sem parecer favorável, não há coleta. |
| **Participante** | Pessoa que consente em participar da pesquisa. Preferir a "paciente", que é termo clínico. |
| **Plataforma Brasil** | Sistema nacional de registro e acompanhamento de pesquisas com seres humanos. |
| **Pseudonimização** | Tratamento que substitui identificadores por um código, mantendo a chave de ligação. É o que a ferramenta faz. |
| **Reidentificação** | Recuperação da identidade de um participante a partir de dados supostamente anônimos. |
| **Retirada de consentimento** | Direito do participante de sair da pesquisa a qualquer momento, com exclusão auditável dos dados. |
| **TCLE** | Termo de Consentimento Livre e Esclarecido: documento lido antes de qualquer item, com versão registrada. |
| **Titular** | Pessoa a quem se referem os dados pessoais. |
| **Tratamento** | Toda operação realizada com dados pessoais: coleta, armazenamento, uso, compartilhamento, eliminação. |
| **Vício de consentimento** | Comprometimento da voluntariedade, por exemplo quando o convite vem do próprio terapeuta. |
| **Voluntariedade** | Condição de o participante poder recusar ou sair sem consequência para o cuidado. |

---

## 7. Técnica e arquitetura

| Termo | Definição |
|---|---|
| **Adapter** | Camada que implementa as abstrações do domínio e da camada de serviço: ORM, repositórios, leitura do arquivo licenciado, exportação. |
| **Agregado** | Conjunto de entidades tratado como unidade de consistência. Aqui: `Instrumento`, `Aplicacao` e `Resultado`. |
| **Append-only** | Trilha em que só se acrescenta; correção é novo registro, nunca sobrescrita. |
| **Banco de itens** | Arquivo licenciado com os itens do instrumento, carregado em runtime e mantido fora do controle de versão. |
| **Bloco** | Trecho da sessão com protocolo, tempo e itens, na ordem de aplicação. |
| **Configuração da coleta** | Protocolos, versões, ordem, modelo de domínios e tempos. Vale para o braço inteiro. |
| **Configuração da sessão** | A configuração da coleta aplicada a um participante, acrescida do braço e de ajustes de acessibilidade. |
| **Container** | Unidade isolada de execução. A aplicação roda em container; o Postgres é externo. |
| **Dicionário de dados** | Documento com uma entrada por coluna exportada, explicando significado e escala. |
| **Docker Compose** | Orquestração da aplicação em containers. |
| **Domínio (camada)** | `domain/`: entidades, objetos de valor, regras e cálculos. Não importa SQLAlchemy, Rich nem framework web. |
| **Entrypoint** | Ponto de entrada: CLI em Rich e, no futuro, a interface web. |
| **Exportação** | Geração de CSV e JSON com escores, metadados e dicionário de dados, em grupos separados por instrumento. |
| **Invariante** | Condição que o agregado garante sempre, como "não existe resposta sem consentimento". |
| **Item** | Uma afirmação do instrumento, respondida em escala Likert de 1 a 6. |
| **Memória de cálculo** | Registro da fórmula, das entradas e da versão do algoritmo que produziu um escore. |
| **Migração** | Alteração versionada do schema do banco. |
| **Modo demonstração** | Execução sem persistência, usada antes da aprovação do CEP e em testes. |
| **Postgres** | Banco relacional já existente, externo ao compose. |
| **Repositório** | Abstração que devolve objetos de domínio, nunca objetos ORM. |
| **Service layer** | Camada de casos de uso: orquestra domínio, repositórios e unidade de trabalho. |
| **Sessão** | Uma administração do instrumento a um participante, com configuração e braço registrados. |
| **Trilha de auditoria** | Registro imutável de criação, alteração, exportação e exclusão. |
| **Unit of Work** | Uma transação por caso de uso: consentimento, respostas, resultado e auditoria entram juntos ou não entram. |
| **Value Object** | Objeto imutável, comparado por valor, que carrega validação. Ex.: `CodigoParticipante`, `Resposta`. |
| **Versionamento** | Registro da versão do instrumento, do banco de itens e do algoritmo em cada resultado. |
| **Volume** | Diretório montado no container. O banco de itens é um volume somente-leitura. |

---

## 8. Segurança da infraestrutura

| Termo | Definição |
|---|---|
| **age** | Ferramenta de criptografia de arquivos usada nos backups. |
| **Backup** | Cópia cifrada do banco, com teste de restauração documentado. |
| **Criptografia em repouso** | Proteção do dado armazenado: disco cifrado, volume cifrado ou coluna cifrada. |
| **Criptografia em trânsito** | Proteção do dado em rede, por TLS. |
| **FileVault** | Criptografia de disco do macOS. |
| **LUKS** | Criptografia de volume em Linux. |
| **pg_dump** | Utilitário de backup lógico do Postgres. |
| **pgcrypto** | Extensão do Postgres para cifrar colunas, quando a criptografia de disco não é suficiente. |
| **Secret** | Credencial fornecida ao container sem ficar na imagem ou no repositório. |
| **sslmode** | Parâmetro da URL de conexão que define o modo de TLS. |
| **verify-full** | Modo que valida o certificado e o nome do host. `require` apenas cifra, sem validar. |

---

## 9. Notação e estatística

| Símbolo | Significado | Onde aparece |
|---|---|---|
| `x_i` | Resposta ao item `i`, em `{1, 2, 3, 4, 5, 6}` | README §5.1 |
| `I_s` | Conjunto de itens do esquema `s` | README §5.1 |
| `S_s` | Soma bruta do esquema `s` (5–30 no YSQ-S3) | README §5.2 |
| `M_s` | Média do esquema `s` (1–6) | README §5.2 |
| `C_s` | Contagem de itens com escore 5 ou 6 no esquema `s` | README §5.2 |
| `D_d` | Escore do domínio `d` | README §5.4 |
| `H_t` | Escore da armadilha `t`: máximo dos quatro valores | README §5.5 |
| `α` | Alfa de Cronbach, consistência interna | README §3.5 |
| `ω` | Ômega de McDonald, consistência interna | README §3.5 |
| `ICC` | Coeficiente de correlação intraclasse | README §3.5 |
| `r` | Coeficiente de correlação | README §3.5 |
| `g` | g de Hedges, tamanho de efeito | README §3.6 |
| `SMD` | Diferença média padronizada | README §3.6 |
| `RR` | Risco relativo | README §3.6 |
| `z` | Escore padronizado: `(M_s − μ_s) / σ_s` | README §5.6 |
| `T` | Escore T: `50 + 10·z` | README §5.6 |

---

## 10. Termos do projeto

| Termo | Definição |
|---|---|
| **schema-check** | Nome do projeto e da ferramenta. Hífen, minúsculas. |
| **Fase 0** | Etapa de documentação, anterior ao código de aplicação. |
| **Documento de regras de negócio** | Especificação das fórmulas, casos-limite, dados ausentes e rastreabilidade. |
| **Matriz de rastreabilidade** | Tabela que liga cada regra à fonte e à versão. |
| **Exclusão auditável** | Exclusão registrada na trilha, com quem solicitou e quando. Ver **Retirada de consentimento** (§6). |

---

## 11. Manutenção

1. **Termo novo** → nova entrada, na seção correspondente.
2. **Sigla nova** → expansão na primeira ocorrência do documento e entrada na §2.
3. **Definição alterada** → atualizar aqui e no documento que a usa, na mesma alteração.
4. **Termo sem fonte** → marcar como **hipótese do projeto**, nunca como padrão científico.
5. **Termo licenciado** → descrever o conceito, nunca reproduzir o item ou a grade de interpretação.

As referências completas estão no README, §14.
