from __future__ import annotations

import pytest

from schema_check.domain.dominios import (
    MODELO_CINCO_DOMINIOS,
    MODELO_PADRAO,
    MODELO_QUATRO_DOMINIOS,
    Agregacao,
    Dominio,
    ModeloDominios,
    obter_modelo,
)
from schema_check.domain.esquemas import Esquema


def test_cada_modelo_cobre_os_18_esquemas_uma_unica_vez() -> None:
    for modelo in (MODELO_CINCO_DOMINIOS, MODELO_QUATRO_DOMINIOS):
        esquemas = modelo.esquemas()
        assert len(esquemas) == 18
        assert set(esquemas) == set(Esquema)


def test_quantidade_de_dominios() -> None:
    assert len(MODELO_CINCO_DOMINIOS.dominios) == 5
    assert len(MODELO_QUATRO_DOMINIOS.dominios) == 4


def test_modelo_de_cinco_agrega_por_soma() -> None:
    assert MODELO_CINCO_DOMINIOS.agregacao is Agregacao.SOMA


def test_modelo_de_quatro_agrega_pela_media_das_subescalas() -> None:
    # Chave de escore de Bach et al. (2018): média dos escores dos esquemas.
    assert MODELO_QUATRO_DOMINIOS.agregacao is Agregacao.MEDIA_DAS_SUBESCALAS


@pytest.mark.parametrize(
    ("esquema", "dominio"),
    [
        (Esquema.ABANDONO, Dominio.AUTONOMIA_DESEMPENHO),
        (Esquema.SUBJUGACAO, Dominio.AUTONOMIA_DESEMPENHO),
        (Esquema.BUSCA_APROVACAO, Dominio.LIMITES_PREJUDICADOS),
        (Esquema.AUTOSSACRIFICIO, Dominio.RESPONSABILIDADE_PADROES),
        (Esquema.NEGATIVIDADE, Dominio.DESCONEXAO_REJEICAO),
        (Esquema.INIBICAO_EMOCIONAL, Dominio.DESCONEXAO_REJEICAO),
        (Esquema.PADROES_INFLEXIVEIS, Dominio.RESPONSABILIDADE_PADROES),
        (Esquema.POSTURA_PUNITIVA, Dominio.RESPONSABILIDADE_PADROES),
    ],
)
def test_esquemas_redistribuidos_no_modelo_de_quatro(esquema: Esquema, dominio: Dominio) -> None:
    assert esquema in MODELO_QUATRO_DOMINIOS.dominios[dominio]


def test_modelo_de_quatro_nao_tem_dominios_exclusivos_do_cinco() -> None:
    assert Dominio.ORIENTACAO_OUTRO not in MODELO_QUATRO_DOMINIOS.dominios
    assert Dominio.SUPERVIGILANCIA_INIBICAO not in MODELO_QUATRO_DOMINIOS.dominios


def test_modelo_padrao_e_o_de_cinco() -> None:
    assert MODELO_PADRAO is ModeloDominios.CINCO
    assert obter_modelo().id is ModeloDominios.CINCO


def test_modelo_aceito_como_texto() -> None:
    assert obter_modelo("4-dominios").id is ModeloDominios.QUATRO


def test_modelo_desconhecido_falha_com_mensagem_util() -> None:
    with pytest.raises(ValueError, match="modelo de domínios desconhecido"):
        obter_modelo("3-dominios")


def test_definicao_e_imutavel() -> None:
    with pytest.raises(TypeError):
        MODELO_CINCO_DOMINIOS.dominios[Dominio.LIMITES_PREJUDICADOS] = ()  # type: ignore[index]
