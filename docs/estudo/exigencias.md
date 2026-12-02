# Exigências da coleta

As perguntas de pesquisa são definidas pelo pesquisador no protocolo aprovado pelo CEP. Esta seção descreve o que a **ferramenta** precisa garantir para que os dados sirvam a essas perguntas.

## 1. Fidelidade ao instrumento

- Itens transcritos sem alteração de texto, ordem ou escala.
- Instruções originais preservadas.
- Aviso de copyright mantido na íntegra.
- Nenhuma "melhoria" de redação, nenhum item reescrito, nenhuma subescala encurtada.

## 2. Equivalência digital/papel

A literatura sustenta a equivalência entre modalidades (Ferronato et al., 2023), mas ela precisa ser preservada no desenho:

- mesma escala de 6 pontos, com rótulos idênticos;
- mesma ordem de itens;
- sem resposta forçada — o participante pode deixar em branco, e isso é registrado;
- sem cronômetro visível, sem pressão de tempo;
- registro do modo de administração para controle no método.

## 3. Completude e qualidade

- Itens em branco são registrados como ausentes, nunca imputados silenciosamente.
- O sistema informa ao participante quantos itens faltam antes da submissão final.
- O pesquisador recebe, por participante, um indicador de completude.
- Tempo de resposta é registrado como metadado, não como critério de exclusão automática.

## 4. Reprodutibilidade

- Cada registro carrega: versão do instrumento, versão do algoritmo de escore, data e hora, modo de administração.
- Recalcular um escore de seis meses atrás deve produzir o mesmo número.
- Mudanças de regra exigem nova versão; versões antigas permanecem disponíveis para reprocessamento.

## 5. Exportação

- Exportação em formato tabular plano (CSV) e em JSON, prontos para R, Python ou SPSS.
- Uma linha por participante, uma coluna por item, mais colunas de escores calculados.
- Dicionário de dados documentado, com o significado de cada coluna.
- Exportação nunca inclui dados identificáveis — porque eles não existem no banco.

## 6. Anonimização

O banco armazena apenas código de participante; a chave de ligação fica com o pesquisador, fora da aplicação. Ver a seção de Pesquisa e ética.

## 7. Dois instrumentos na mesma coleta

A coleta aplica YSQ-S3 e triagem Lifetraps, mas os trata como dois instrumentos distintos — não como duas partes de um mesmo escore. Ver a seção de Instrumentos.
