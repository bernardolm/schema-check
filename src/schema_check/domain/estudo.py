"""Desenho da coleta com dois instrumentos e ordem contrabalanceada.

A coleta aplica YSQ-S3 e a triagem Lifetraps. Os dois braços têm **conteúdo
idêntico** e diferem apenas na ordem: é isso que permite separar efeito de
instrumento de efeito de ordem. A análise, porém, é sempre separada.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from schema_check.domain.dominios import ModeloDominios
from schema_check.domain.protocolos import ConfiguracaoSessao, Protocolo, ProtocoloConfig


class Braco(StrEnum):
    YSQ_PRIMEIRO = "ysq-primeiro"
    LIFETRAPS_PRIMEIRO = "lifetraps-primeiro"


@dataclass(frozen=True, slots=True)
class ConfiguracaoEstudo:
    """Os dois instrumentos e o modelo de domínios da coleta."""

    ysq: ProtocoloConfig
    lifetraps: ProtocoloConfig
    modelo_dominios: ModeloDominios

    def __post_init__(self) -> None:
        if self.ysq.protocolo is not Protocolo.YSQ_S3:
            raise ValueError("o instrumento YSQ da coleta deve ser o YSQ-S3")
        if self.lifetraps.protocolo is not Protocolo.LIFETRAPS_TRIAGEM:
            raise ValueError(
                "a coleta usa a triagem Lifetraps; testes de capítulo são opcionais e "
                "configurados à parte"
            )

    def sessao(self, braco: Braco) -> ConfiguracaoSessao:
        """Monta a sessão do braço, com a ordem correspondente."""
        protocolos = (
            (self.ysq, self.lifetraps)
            if braco is Braco.YSQ_PRIMEIRO
            else (self.lifetraps, self.ysq)
        )
        return ConfiguracaoSessao(protocolos=protocolos, modelo_dominios=self.modelo_dominios)

    def sessoes(self) -> dict[Braco, ConfiguracaoSessao]:
        """As duas sessões possíveis, para conferência e testes."""
        return {braco: self.sessao(braco) for braco in Braco}
