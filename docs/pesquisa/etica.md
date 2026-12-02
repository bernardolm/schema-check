# Ética em pesquisa e conformidade

Esta seção não é burocracia. É o que separa uma ferramenta de coleta de dados de um problema ético.

## CEP e CONEP

A pesquisa com seres humanos no Brasil exige aprovação de um **Comitê de Ética em Pesquisa** credenciado, com registro na **Plataforma Brasil**, conforme a Resolução CNS nº 466/2012 e, no que couber, a Resolução CNS nº 510/2016.

Consequências operacionais para a ferramenta:

| Exigência | Implicação |
|---|---|
| Aprovação prévia | **Nenhuma coleta** pode ocorrer antes do parecer favorável. O sistema deve poder operar em modo "demonstração" sem gravar dados. |
| Número do CAAE | Registrado na configuração da coleta e nos metadados de cada sessão. |
| Protocolo aprovado | O instrumento, as instruções e o TCLE aplicados devem ser exatamente os aprovados. |
| Emenda | Mudança de item, de ordem ou de texto exige emenda ao CEP antes de entrar em uso. |
| Relatório | A ferramenta deve permitir exportar o quantitativo de coletas para o relatório final. |

## TCLE e consentimento

O **Termo de Consentimento Livre e Esclarecido** é a base da participação. A ferramenta precisa tratá-lo como parte do fluxo, não como anexo:

- o participante lê o TCLE **antes** de qualquer item do instrumento;
- o consentimento é registrado com **versão do TCLE** e **data/hora**, sem exigir assinatura nominal no sistema (a via assinada fica com o pesquisador, em papel ou plataforma institucional);
- o participante pode **interromper a qualquer momento**, e a interrupção é registrada;
- a **retirada de consentimento** é prevista: o pesquisador pode solicitar a exclusão dos dados daquele código, e a ferramenta executa a exclusão de forma auditável;
- o participante recebe uma via ou cópia digital do termo.

> **Ponto de atenção:** consentimento em pesquisa com participantes que são pacientes do pesquisador exige cuidado redobrado com voluntariedade. Ver Vínculo terapêutico e pesquisa.

## Anonimização e LGPD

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
