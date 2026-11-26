from __future__ import annotations

from collections.abc import Sequence

import pytest

from schema_check.domain.dominios import ModeloDominios
from schema_check.domain.esquemas import Esquema
from schema_check.domain.protocolos import (
    Armadilha,
    ConfiguracaoSessao,
    Protocolo,
    ProtocoloConfig,
    Tempo,
)
from schema_check.domain.sessao import Item, planejar_sessao


class BancoSintetico:
    """Banco de itens fictícios: nenhum texto licenciado entra nos testes."""

    def listar(
        self,
        protocolo: Protocolo,
        versao: str,
        armadilha: Armadilha | None = None,
    ) -> Sequence[Item]:
        if protocolo is Protocolo.YSQ_S3:
            return [
                Item(
                    id=f"ysq-{esquema.value}-{n}",
                    texto=f"Item sintético {esquema.value} {n}",
                    protocolo=protocolo,
                    esquema=esquema,
                )
                for esquema in Esquema
                for n in range(5)
            ]

        if protocolo is Protocolo.LIFETRAPS_TRIAGEM:
            return [
                Item(
                    id=f"triagem-{item.value}-{n}",
                    texto=f"Item sintético {item.value} {n}",
                    protocolo=protocolo,
                    armadilha=item,
                )
                for item in Armadilha
                for n in range(2)
            ]

        assert armadilha is not None
        return [
            Item(
                id=f"capitulo-{armadilha.value}-{n}",
                texto=f"Item sintético {armadilha.value} {n}",
                protocolo=protocolo,
                armadilha=armadilha,
            )
            for n in range(10)
        ]


def _ysq() -> ProtocoloConfig:
    return ProtocoloConfig(protocolo=Protocolo.YSQ_S3, versao="ysq-s3.br-2020")


def _triagem() -> ProtocoloConfig:
    return ProtocoloConfig(protocolo=Protocolo.LIFETRAPS_TRIAGEM, versao="reinvente-1994")


def _capitulo(*armadilhas: Armadilha) -> ProtocoloConfig:
    return ProtocoloConfig(
        protocolo=Protocolo.LIFETRAPS_CAPITULO,
        versao="reinvente-1994",
        armadilhas=armadilhas,
    )


def test_sessao_apenas_ysq_tem_um_bloco_de_90_itens() -> None:
    config = ConfiguracaoSessao((_ysq(),), modelo_dominios=ModeloDominios.CINCO)

    blocos = planejar_sessao(config, BancoSintetico())

    assert len(blocos) == 1
    assert blocos[0].protocolo is Protocolo.YSQ_S3
    assert blocos[0].tempo is Tempo.UNICO
    assert len(blocos[0].itens) == 90


def test_ysq_exige_modelo_de_dominios_explicito() -> None:
    with pytest.raises(ValueError, match="modelo de domínios"):
        ConfiguracaoSessao((_ysq(),))


def test_modelo_de_dominios_proibido_sem_ysq() -> None:
    with pytest.raises(ValueError, match="só se aplica ao YSQ"):
        ConfiguracaoSessao((_triagem(),), modelo_dominios=ModeloDominios.QUATRO)


def test_triagem_gera_dois_blocos_nos_tempos_certos() -> None:
    blocos = planejar_sessao(ConfiguracaoSessao((_triagem(),)), BancoSintetico())

    assert [bloco.tempo for bloco in blocos] == [Tempo.INFANCIA, Tempo.AGORA]
    assert all(len(bloco.itens) == 22 for bloco in blocos)


def test_capitulo_gera_um_bloco_por_armadilha() -> None:
    config = ConfiguracaoSessao((_capitulo(Armadilha.ABANDONO, Armadilha.ARROGO),))

    blocos = planejar_sessao(config, BancoSintetico())

    assert [bloco.armadilha for bloco in blocos] == [Armadilha.ABANDONO, Armadilha.ARROGO]
    assert all(len(bloco.itens) == 10 for bloco in blocos)


def test_ordem_dos_protocolos_e_respeitada() -> None:
    banco = BancoSintetico()
    ysq_primeiro = ConfiguracaoSessao((_ysq(), _triagem()), modelo_dominios=ModeloDominios.CINCO)
    lifetraps_primeiro = ConfiguracaoSessao(
        (_triagem(), _ysq()), modelo_dominios=ModeloDominios.CINCO
    )

    assert planejar_sessao(ysq_primeiro, banco)[0].protocolo is Protocolo.YSQ_S3
    assert planejar_sessao(lifetraps_primeiro, banco)[0].protocolo is Protocolo.LIFETRAPS_TRIAGEM


def test_protocolo_repetido_falha() -> None:
    with pytest.raises(ValueError, match="protocolo repetido"):
        ConfiguracaoSessao((_ysq(), _ysq()), modelo_dominios=ModeloDominios.CINCO)


def test_sessao_sem_protocolo_falha() -> None:
    with pytest.raises(ValueError, match="ao menos um protocolo"):
        ConfiguracaoSessao(())


def test_triagem_recusa_tempos_customizados() -> None:
    with pytest.raises(ValueError, match="infância e agora"):
        ProtocoloConfig(
            protocolo=Protocolo.LIFETRAPS_TRIAGEM,
            versao="reinvente-1994",
            tempos=(Tempo.AGORA,),
        )


def test_capitulo_exige_armadilha() -> None:
    with pytest.raises(ValueError, match="ao menos uma armadilha"):
        ProtocoloConfig(protocolo=Protocolo.LIFETRAPS_CAPITULO, versao="reinvente-1994")


def test_versao_vazia_falha() -> None:
    with pytest.raises(ValueError, match="versão"):
        ProtocoloConfig(protocolo=Protocolo.YSQ_S3, versao="  ")


class BancoComItemDeOutroProtocolo(BancoSintetico):
    def listar(
        self,
        protocolo: Protocolo,
        versao: str,
        armadilha: Armadilha | None = None,
    ) -> Sequence[Item]:
        itens = super().listar(protocolo, versao, armadilha)
        intruso = Item(id="intruso", texto="Item sintético", protocolo=Protocolo.LIFETRAPS_TRIAGEM)
        return [*itens, intruso]


class BancoComItemRepetido(BancoSintetico):
    def listar(
        self,
        protocolo: Protocolo,
        versao: str,
        armadilha: Armadilha | None = None,
    ) -> Sequence[Item]:
        itens = super().listar(protocolo, versao, armadilha)
        return [*itens, itens[0]]


class BancoComArmadilhaTrocada(BancoSintetico):
    def listar(
        self,
        protocolo: Protocolo,
        versao: str,
        armadilha: Armadilha | None = None,
    ) -> Sequence[Item]:
        itens = super().listar(protocolo, versao, armadilha)
        trocado = Item(
            id="trocado",
            texto="Item sintético",
            protocolo=protocolo,
            armadilha=Armadilha.ARROGO,
        )
        return [*itens, trocado]


def test_banco_com_item_de_outro_protocolo_falha() -> None:
    config = ConfiguracaoSessao((_ysq(),), modelo_dominios=ModeloDominios.CINCO)

    with pytest.raises(ValueError, match="outro protocolo"):
        planejar_sessao(config, BancoComItemDeOutroProtocolo())


def test_banco_com_item_repetido_falha() -> None:
    config = ConfiguracaoSessao((_triagem(),))

    with pytest.raises(ValueError, match="item repetido"):
        planejar_sessao(config, BancoComItemRepetido())


def test_capitulo_recusa_item_de_outra_armadilha() -> None:
    config = ConfiguracaoSessao((_capitulo(Armadilha.ABANDONO),))

    with pytest.raises(ValueError, match="outra armadilha"):
        planejar_sessao(config, BancoComArmadilhaTrocada())


def test_consulta_protocolo_na_configuracao() -> None:
    config = ConfiguracaoSessao((_ysq(),), modelo_dominios=ModeloDominios.QUATRO)

    assert config.protocolo(Protocolo.YSQ_S3) is not None
    assert config.protocolo(Protocolo.LIFETRAPS_TRIAGEM) is None
