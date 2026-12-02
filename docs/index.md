# schema-check

Documentação do **schema-check** — ferramenta de coleta e correção de instrumentos de Terapia do Esquema para uma pesquisa de mestrado.

Este site reúne toda a parte teórica, documental e de pesquisa do projeto: o estudo, o instrumento, o modelo de pontuação, a ética em pesquisa, o licenciamento, o glossário, a especificação técnica e as regras de negócio.

A [mecânica do projeto](https://github.com/bernardolm/schema-check) — como gerar este website, usar o Docker e rodar os comandos do Makefile — está no repositório principal (README.md).

!!! info "Como ler esta documentação"

    O site foi organizado para apresentar o **estudo e a pesquisa primeiro** e a **especificação técnica depois**. Cada página deve apontar para fontes mais específicas quando necessário. Use a busca no topo para localizar um tema, decisão ou referência.

<div class="grid cards" markdown>

- :material-school-outline: **Estudo de mestrado**

    ***

    Contexto da pesquisa, fundamentação científica, instrumentos (YSQ-S3 e Lifetraps), exigências da coleta e modelo de pontuação.

    [Ir para o estudo](estudo/index.md)

- :material-file-cog-outline: **Pesquisa e ética**

    ***

    Ética em pesquisa, CEP/CONEP, LGPD, TCLE, licenciamento dos instrumentos e vínculo terapêutico.

    [Ver pesquisa e ética](pesquisa/index.md)

- :material-book-outline: **Glossário**

    ***

    Termos, siglas e notação usados em todo o projeto.

    [Ver glossário](glossario/index.md)

- :material-file-document-outline: **Especificação técnica**

    ***

    Escopo do sistema, requisitos, arquitetura Cosmic Python, infraestrutura e etapas de implementação.

    [Ver especificação](especificacao/index.md)

- :material-file-text-search-outline: **Regras de negócio**

    ***

    Fórmulas, casos-limite, dados ausentes e matriz de rastreabilidade (fase 1 — em preparação).

    [Ver regras de negócio](regras-de-negocio/index.md)

- :material-file-cog-outline: **Conformidade**

    ***

    Segurança da infraestrutura, criptografia, backup, auditoria e incidentes.

    [Ver conformidade](conformidade/index.md)

- :material-cog-outline: **Técnico**

    ***

    Arquitetura, camadas, casos de uso e anti-padrões.

    [Ver técnico](tecnico/index.md)

</div>

## Atalhos

- [Sobre o projeto](estudo/contexto.md)
- [Instrumentos (YSQ-S3 e Lifetraps)](estudo/instrumentos.md)
- [Modelo de pontuação e índices](estudo/pontuacao.md)
- [Glossário de termos e siglas](glossario/glossario.md)
- [Referências bibliográficas](estudo/referencias.md)

## Referências

- [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) — tema do site.
- [Cosmic Python](https://cosmicpython.com/) — padrão arquitetural adotado.
- [C4 model](https://c4model.com/) — referência para diagramas de arquitetura.
