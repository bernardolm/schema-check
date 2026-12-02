# Requisitos

## Funcionais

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

## Não funcionais

| ID | Requisito |
|---|---|
| RNF-01 | Determinismo nos cálculos, com aritmética decimal e arredondamento documentado |
| RNF-02 | Nenhum item licenciado no repositório, em logs ou em exports de código |
| RNF-03 | Criptografia em trânsito e em repouso |
| RNF-04 | Ausência total de telemetria e de chamadas a terceiros |
| RNF-05 | Trilha de auditoria imutável para criação, alteração e exclusão |
| RNF-06 | Acessibilidade (WCAG 2.1 AA) e uso em celular |
| RNF-07 | Backup criptografado com teste de restauração documentado |
