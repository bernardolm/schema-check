# Especificação técnica

Esta seção reúne a **parte técnica do projeto**: escopo do sistema, requisitos, arquitetura, stack, infraestrutura e etapas de implementação.

A **fundamentação científica**, o **estudo**, a **pesquisa**, as **referências** e o **glossário** estão nas outras seções deste site. Esta separação é deliberada: quem lê o estudo está lendo a pesquisa; quem quer saber como o sistema será construído está lendo a especificação.

!!! warning "Fase 0 — documentação"

    Ainda não existe código de aplicação, banco de itens nem motor de escore. Este repositório contém apenas o estudo que fundamenta o projeto.

<div class="grid cards" markdown>

- :material-file-document-outline: **Escopo do sistema**

    ***

    O que a ferramenta faz, o que não faz e a configuração por coleta.

    [Ir para o escopo](escopo.md)

- :material-clipboard-list-outline: **Requisitos**

    ***

    Requisitos funcionais (RF-01 a RF-18) e não funcionais (RNF-01 a RNF-07).

    [Ir para os requisitos](requisitos.md)

- :material-layers: **Arquitetura**

    ***

    Camadas, regra de dependência, modo de participar do usuário, topologia de execução, Postgres, segurança da conexão.

    [Ir para a arquitetura](arquitetura.md)

- :material-server-outline: **Infraestrutura e execução**

    ***

    Docker Compose, Postgres externo, formas de conexão, imagem de produção, servidor web_server.py.

    [Ir para a infraestrutura](infraestrutura.md)

- :material-clock-outline: **Etapas do projeto**

    ***

    As 8 etapas de implementação, da fundação à coleta real.

    [Ir para as etapas](etapas.md)

</div>
