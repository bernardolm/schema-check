from __future__ import annotations

import pytest

from schema_check.domain.dominios import ModeloDominios
from schema_check.domain.estudo import Braco, ConfiguracaoEstudo
from schema_check.domain.protocolos import Armadilha, Protocolo, ProtocoloConfig


def _estudo() -> ConfiguracaoEstudo:
    return ConfiguracaoEstudo(
        ysq=ProtocoloConfig(protocolo=Protocolo.YSQ_S3, versao="ysq-s3.br-2020"),
        lifetraps=ProtocoloConfig(protocolo=Protocolo.LIFETRAPS_TRIAGEM, versao="reinvente-1994"),
        modelo_dominios=ModeloDominios.CINCO,
    )


def test_braco_ysq_primeiro_comeca_pelo_ysq() -> None:
    sessao = _estudo().sessao(Braco.YSQ_PRIMEIRO)

    assert [config.protocolo for config in sessao.protocolos] == [
        Protocolo.YSQ_S3,
        Protocolo.LIFETRAPS_TRIAGEM,
    ]


def test_braco_lifetraps_primeiro_comeca_pela_triagem() -> None:
    sessao = _estudo().sessao(Braco.LIFETRAPS_PRIMEIRO)

    assert [config.protocolo for config in sessao.protocolos] == [
        Protocolo.LIFETRAPS_TRIAGEM,
        Protocolo.YSQ_S3,
    ]


def test_os_dois_bracos_tem_conteudo_identico() -> None:
    sessoes = _estudo().sessoes()

    conteudos = {
        frozenset(config.protocolo for config in sessao.protocolos) for sessao in sessoes.values()
    }

    assert len(conteudos) == 1


def test_os_dois_bracos_herdam_o_mesmo_modelo_de_dominios() -> None:
    estudo = _estudo()

    assert all(
        sessao.modelo_dominios is ModeloDominios.CINCO for sessao in estudo.sessoes().values()
    )


def test_estudo_exige_ysq_s3() -> None:
    with pytest.raises(ValueError, match="deve ser o YSQ-S3"):
        ConfiguracaoEstudo(
            ysq=ProtocoloConfig(protocolo=Protocolo.LIFETRAPS_TRIAGEM, versao="x"),
            lifetraps=ProtocoloConfig(protocolo=Protocolo.LIFETRAPS_TRIAGEM, versao="x"),
            modelo_dominios=ModeloDominios.CINCO,
        )


def test_estudo_exige_triagem_e_nao_teste_de_capitulo() -> None:
    with pytest.raises(ValueError, match="testes de capítulo"):
        ConfiguracaoEstudo(
            ysq=ProtocoloConfig(protocolo=Protocolo.YSQ_S3, versao="x"),
            lifetraps=ProtocoloConfig(
                protocolo=Protocolo.LIFETRAPS_CAPITULO,
                versao="x",
                armadilhas=(Armadilha.ABANDONO,),
            ),
            modelo_dominios=ModeloDominios.CINCO,
        )


def test_versao_dos_instrumentos_e_a_mesma_nos_dois_bracos() -> None:
    sessoes = _estudo().sessoes()

    versoes = {
        braco: {config.protocolo: config.versao for config in sessao.protocolos}
        for braco, sessao in sessoes.items()
    }

    assert versoes[Braco.YSQ_PRIMEIRO] == versoes[Braco.LIFETRAPS_PRIMEIRO]
