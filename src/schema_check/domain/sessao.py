"""Montagem da sessão a partir da configuração da coleta.

O planejador não conhece o texto dos itens: ele pede ao banco licenciado os
itens de cada protocolo, versão e armadilha, e devolve os blocos na ordem
configurada. Assim, trocar de instrumento não altera o código da sessão.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol

from schema_check.domain.esquemas import Esquema
from schema_check.domain.protocolos import (
    Armadilha,
    ConfiguracaoSessao,
    Protocolo,
    ProtocoloConfig,
    Tempo,
)


@dataclass(frozen=True, slots=True)
class Item:
    """Um item já resolvido pelo banco licenciado."""

    id: str
    texto: str
    protocolo: Protocolo
    esquema: Esquema | None = None
    armadilha: Armadilha | None = None


class BancoDeItens(Protocol):
    """Fonte dos itens. Implementada pelo adaptador do arquivo licenciado."""

    def listar(
        self,
        protocolo: Protocolo,
        versao: str,
        armadilha: Armadilha | None = None,
    ) -> Sequence[Item]: ...


@dataclass(frozen=True, slots=True)
class Bloco:
    """Um trecho da sessão: protocolo, tempo e itens, na ordem de aplicação."""

    protocolo: Protocolo
    versao: str
    tempo: Tempo
    armadilha: Armadilha | None
    itens: tuple[Item, ...]


def _validar_itens(
    itens: Sequence[Item], config: ProtocoloConfig, armadilha: Armadilha | None
) -> None:
    if not itens:
        raise ValueError(f"{config.protocolo}: banco não devolveu itens")

    ids = [item.id for item in itens]
    if len(set(ids)) != len(ids):
        raise ValueError(f"{config.protocolo}: item repetido no bloco")

    for item in itens:
        if item.protocolo is not config.protocolo:
            raise ValueError(f"{config.protocolo}: item {item.id!r} pertence a outro protocolo")
        if config.protocolo is Protocolo.YSQ_S3 and item.esquema is None:
            raise ValueError(f"YSQ-S3: item {item.id!r} sem esquema")
        if config.protocolo is Protocolo.LIFETRAPS_CAPITULO and item.armadilha is not armadilha:
            raise ValueError(f"teste de capítulo: item {item.id!r} de outra armadilha")
        if config.protocolo is Protocolo.LIFETRAPS_TRIAGEM and item.armadilha is None:
            raise ValueError(f"triagem: item {item.id!r} sem armadilha")


def planejar_sessao(config: ConfiguracaoSessao, banco: BancoDeItens) -> tuple[Bloco, ...]:
    """Monta os blocos da sessão na ordem da configuração."""
    blocos: list[Bloco] = []

    for protocolo_config in config.protocolos:
        if protocolo_config.protocolo is Protocolo.YSQ_S3:
            itens = tuple(banco.listar(protocolo_config.protocolo, protocolo_config.versao))
            _validar_itens(itens, protocolo_config, armadilha=None)
            blocos.append(
                Bloco(
                    protocolo=protocolo_config.protocolo,
                    versao=protocolo_config.versao,
                    tempo=Tempo.UNICO,
                    armadilha=None,
                    itens=itens,
                )
            )

        elif protocolo_config.protocolo is Protocolo.LIFETRAPS_TRIAGEM:
            itens = tuple(banco.listar(protocolo_config.protocolo, protocolo_config.versao))
            _validar_itens(itens, protocolo_config, armadilha=None)
            for tempo in protocolo_config.tempos:
                blocos.append(
                    Bloco(
                        protocolo=protocolo_config.protocolo,
                        versao=protocolo_config.versao,
                        tempo=tempo,
                        armadilha=None,
                        itens=itens,
                    )
                )

        else:  # LIFETRAPS_CAPITULO
            for armadilha in protocolo_config.armadilhas:
                itens = tuple(
                    banco.listar(protocolo_config.protocolo, protocolo_config.versao, armadilha)
                )
                _validar_itens(itens, protocolo_config, armadilha)
                blocos.append(
                    Bloco(
                        protocolo=protocolo_config.protocolo,
                        versao=protocolo_config.versao,
                        tempo=Tempo.UNICO,
                        armadilha=armadilha,
                        itens=itens,
                    )
                )

    return tuple(blocos)
