# Escopo do sistema

## O que a ferramenta faz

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

## O que a ferramenta não faz

- Não emite diagnóstico, laudo ou parecer.
- Não produz documento clínico. A saída é uma tabela de escores.
- Não interpreta resultados por conta própria — não gera texto conclusivo.
- Não usa IA para interpretar respostas.
- Não coleta nome, e-mail, CPF, telefone ou IP.
- Não envia dados para serviços de terceiros.
- Não permite edição silenciosa de registros já submetidos.
- Não publica nem distribui os itens do instrumento.
- Não inventa normas populacionais que não existem.

## Configuração por coleta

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

A sessão apresenta **apenas** os blocos previstos. Item fora da configuração não aparece; protocolo não habilitado não roda; e a configuração aplicada é gravada nos metadados de cada sessão.

> **Custo de resposta:** YSQ-S3 (90 itens) + triagem (22 afirmações × 2 tempos = 44 respostas) = 134 respostas. Com testes de capítulo, some 10 por armadilha. Isso entra no TCLE e no método.
