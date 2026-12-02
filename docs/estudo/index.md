# Estudo de mestrado

O schema-check foi desenvolvido para a **dissertação de mestrado** de um psicólogo, que utilizará a ferramenta para coletar dados de participantes que consentirem por escrito em participar do estudo. Os dados coletados são pseudonimizados e servem de insumo para a análise da pesquisa.

Esta seção reúne o contexto, a fundamentação científica, os instrumentos, as exigências da coleta, o modelo de pontuação, os princípios do projeto e as referências bibliográficas.

!!! warning "Fase 0 — documentação"

    Ainda não existe código de aplicação, banco de itens nem motor de escore. Este repositório contém apenas o estudo que fundamenta o projeto.

<div class="grid cards" markdown>

- :material-file-cog-outline: **Contexto da pesquisa**

    ***

    Natureza do estudo, instrumentos, participantes, dados, fontes e produto final.

    [Ir para o contexto](contexto.md)

- :material-book-open-outline: **Fundamentação científica**

    ***

    Modelo teórico da Terapia do Esquema, EIDs, domínios, instrumentos de avaliação, evidências psicométricas, eficácia clínica e adaptação brasileira.

    [Ir para o fundamento](fundamento-teorico.md)

- :material-checklist-outline: **Exigências da coleta**

    ***

    Fidelidade ao instrumento, equivalência digital/papel, completude, reprodutibilidade, exportação, anonimização e dois instrumentos na mesma coleta.

    [Ir para as exigências](exigencias.md)

- :material-calculator-outline: **Modelo de pontuação e índices**

    ***

    Notação, fórmulas do YSQ, indicadores de ativação, escores por domínio, protocolo Lifetraps, índices e níveis de intensidade, dados ausentes.

    [Ir para a pontuação](pontuacao.md)

- :material-balance-scale-outline: **Princípios do projeto**

    ***

    Rastreabilidade da regra, versionamento, separação entre medida e interpretação, nada de caixa-preta, conservadorismo na linguagem, reprodutibilidade.

    [Ir para os princípios](principios.md)

- :material-book-bibliography-outline: **Referências bibliográficas**

    ***

    Obras fundadoras, instrumentos, psicometria do YSQ, adaptação brasileira, eficácia clínica e regulação/ética em pesquisa.

    [Ir para as referências](referencias.md)

</div>

## Sobre este projeto

Este repositório documenta o **schema-check**, uma ferramenta web para aplicar, corrigir e tabular os instrumentos de identificação de esquemas da Terapia do Esquema em contexto de pesquisa.

**O que é:** uma calculadora de instrumento. Padroniza a aplicação, garante o cálculo correto dos escores e exporta dados rastreáveis e anonimizados.

**O que não é:** um produto, um serviço, um instrumento diagnóstico, um gerador de laudo ou uma ferramenta de autoavaliação aberta ao público.

A ferramenta vai até onde termina a automação. O que vem depois é ato clínico, e não é automatizável. Não existe, no escopo deste projeto, geração automática de texto interpretativo, de parecer ou de laudo. A saída da ferramenta é uma **tabela de escores** — e nada além disso.

## Meu papel e o que ele não é

Sou paciente do pesquisador e, ao mesmo tempo, desenvolvedor da ferramenta. Essa dupla posição é legítima, mas precisa ser **declarada ao CEP** e tratada com cuidado.

Em concreto, isso significa que:

- não participo da coleta;
- não tenho acesso à chave que liga código de participante a pessoa;
- não participo da análise dos dados;
- não influencio o desenho do estudo.
