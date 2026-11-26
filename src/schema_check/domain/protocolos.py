"""Protocolos aplicáveis e configuração de uma sessão de coleta.

A sessão não tem instrumento fixo: ela é montada a partir da configuração da
**coleta**. O que varia por participante é apenas o braço ao qual ele foi
alocado e ajustes de acessibilidade — nunca o conteúdo do instrumento.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from schema_check.domain.dominios import ModeloDominios


class Protocolo(StrEnum):
    YSQ_S3 = "ysq-s3"
    LIFETRAPS_TRIAGEM = "lifetraps-triagem"
    LIFETRAPS_CAPITULO = "lifetraps-capitulo"


class Armadilha(StrEnum):
    """As 11 armadilhas da vida de *Reinvente sua Vida*."""

    ABANDONO = "abandono"
    DESCONFIANCA_ABUSO = "desconfianca-abuso"
    PRIVACAO_EMOCIONAL = "privacao-emocional"
    ISOLAMENTO_SOCIAL = "isolamento-social"
    DEFECTIVIDADE = "defectividade"
    FRACASSO = "fracasso"
    DEPENDENCIA = "dependencia"
    VULNERABILIDADE = "vulnerabilidade"
    SUBJUGACAO = "subjugacao"
    PADROES_INFLEXIVEIS = "padroes-inflexiveis"
    ARROGO = "arrogo"


class Tempo(StrEnum):
    """Janela de resposta. O YSQ e os testes de capítulo têm tempo único."""

    UNICO = "unico"
    INFANCIA = "infancia"
    AGORA = "agora"


_TEMPOS_PADRAO: dict[Protocolo, tuple[Tempo, ...]] = {
    Protocolo.YSQ_S3: (Tempo.UNICO,),
    Protocolo.LIFETRAPS_TRIAGEM: (Tempo.INFANCIA, Tempo.AGORA),
    Protocolo.LIFETRAPS_CAPITULO: (Tempo.UNICO,),
}


@dataclass(frozen=True, slots=True)
class ProtocoloConfig:
    """Um protocolo dentro da sessão, com versão e recorte."""

    protocolo: Protocolo
    versao: str
    armadilhas: tuple[Armadilha, ...] = ()
    tempos: tuple[Tempo, ...] = ()

    def __post_init__(self) -> None:
        if not self.versao.strip():
            raise ValueError("a versão do protocolo não pode ser vazia")

        if not self.tempos:
            object.__setattr__(self, "tempos", _TEMPOS_PADRAO[self.protocolo])

        if self.protocolo is Protocolo.YSQ_S3:
            if self.armadilhas:
                raise ValueError("o YSQ-S3 não usa armadilhas")
            if self.tempos != (Tempo.UNICO,):
                raise ValueError("o YSQ-S3 tem um único tempo de resposta")

        elif self.protocolo is Protocolo.LIFETRAPS_TRIAGEM:
            if self.armadilhas:
                raise ValueError("a triagem cobre as 11 armadilhas; não selecione armadilhas")
            if self.tempos != (Tempo.INFANCIA, Tempo.AGORA):
                raise ValueError("a triagem exige os tempos infância e agora")

        else:  # LIFETRAPS_CAPITULO
            if not self.armadilhas:
                raise ValueError("o teste de capítulo exige ao menos uma armadilha")
            if len(set(self.armadilhas)) != len(self.armadilhas):
                raise ValueError("armadilha repetida no teste de capítulo")
            if self.tempos != (Tempo.UNICO,):
                raise ValueError("o teste de capítulo tem um único tempo de resposta")


@dataclass(frozen=True, slots=True)
class ConfiguracaoSessao:
    """Configuração de uma coleta: protocolos, ordem e modelo de domínios.

    A ordem dos protocolos na tupla é a ordem de aplicação. Contrabalanceamento
    é feito criando configurações distintas por braço de pesquisa.
    """

    protocolos: tuple[ProtocoloConfig, ...]
    modelo_dominios: ModeloDominios | None = None

    def __post_init__(self) -> None:
        if not self.protocolos:
            raise ValueError("a sessão precisa de ao menos um protocolo")

        tipos = [config.protocolo for config in self.protocolos]
        if len(set(tipos)) != len(tipos):
            raise ValueError("protocolo repetido na sessão")

        tem_ysq = Protocolo.YSQ_S3 in tipos
        if tem_ysq and self.modelo_dominios is None:
            raise ValueError("escolha explicitamente o modelo de domínios ao aplicar o YSQ-S3")
        if not tem_ysq and self.modelo_dominios is not None:
            raise ValueError("modelo de domínios só se aplica ao YSQ-S3")

    def protocolo(self, tipo: Protocolo) -> ProtocoloConfig | None:
        """Devolve a configuração do protocolo, se ele estiver na sessão."""
        return next((config for config in self.protocolos if config.protocolo is tipo), None)
