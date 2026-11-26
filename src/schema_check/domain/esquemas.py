"""Os 18 Esquemas Iniciais Desadaptativos do modelo de Young.

Os identificadores são estáveis e independentes do texto dos itens: o banco de
itens licenciado referencia estes códigos, e a troca de versão do instrumento
não renomeia o construto.
"""

from __future__ import annotations

from enum import StrEnum


class Esquema(StrEnum):
    PRIVACAO_EMOCIONAL = "privacao-emocional"
    ABANDONO = "abandono"
    DESCONFIANCA = "desconfianca"
    ISOLAMENTO_SOCIAL = "isolamento-social"
    DEFECTIVIDADE = "defectividade"
    DEPENDENCIA = "dependencia"
    VULNERABILIDADE = "vulnerabilidade"
    EMARANHAMENTO = "emaranhamento"
    FRACASSO = "fracasso"
    ARROGO = "arrogo"
    AUTOCONTROLE = "autocontrole"
    SUBJUGACAO = "subjugacao"
    AUTOSSACRIFICIO = "autossacrificio"
    BUSCA_APROVACAO = "busca-aprovacao"
    NEGATIVIDADE = "negatividade"
    INIBICAO_EMOCIONAL = "inibicao-emocional"
    PADROES_INFLEXIVEIS = "padroes-inflexiveis"
    POSTURA_PUNITIVA = "postura-punitiva"
