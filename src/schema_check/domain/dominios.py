"""Modelos de agrupamento dos 18 esquemas em domínios.

Dois recortes, ambos configuráveis por coleta:

- **5 domínios** — agrupamento teórico de Young, Klosko & Weishaar (2003).
- **4 domínios** — solução fatorial de Bach, Lockwood & Young (2018), com
  chave de escore publicada.

O modelo de 4 domínios **não** é uma fusão dos dois últimos domínios do modelo
de 5: há redistribuição de oito esquemas. Por isso a configuração carrega a
composição e a regra de agregação, não apenas um rótulo.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType

from schema_check.domain.esquemas import Esquema


class ModeloDominios(StrEnum):
    CINCO = "5-dominios"
    QUATRO = "4-dominios"


class Dominio(StrEnum):
    DESCONEXAO_REJEICAO = "desconexao-rejeicao"
    AUTONOMIA_DESEMPENHO = "autonomia-desempenho"
    LIMITES_PREJUDICADOS = "limites-prejudicados"
    ORIENTACAO_OUTRO = "orientacao-outro"
    SUPERVIGILANCIA_INIBICAO = "supervigilancia-inibicao"
    RESPONSABILIDADE_PADROES = "responsabilidade-padroes"


class Agregacao(StrEnum):
    """Como os escores dos esquemas viram escore de domínio."""

    SOMA = "soma"
    MEDIA_DAS_SUBESCALAS = "media-das-subescalas"


@dataclass(frozen=True, slots=True)
class DefinicaoModelo:
    id: ModeloDominios
    nome: str
    fonte: str
    agregacao: Agregacao
    dominios: Mapping[Dominio, tuple[Esquema, ...]]

    def esquemas(self) -> tuple[Esquema, ...]:
        """Todos os esquemas do modelo, na ordem dos domínios."""
        return tuple(esquema for esquemas in self.dominios.values() for esquema in esquemas)


def _congelar(
    dominios: Mapping[Dominio, tuple[Esquema, ...]],
) -> Mapping[Dominio, tuple[Esquema, ...]]:
    return MappingProxyType(dict(dominios))


MODELO_CINCO_DOMINIOS = DefinicaoModelo(
    id=ModeloDominios.CINCO,
    nome="Cinco domínios",
    fonte="Young, Klosko & Weishaar (2003)",
    agregacao=Agregacao.SOMA,
    dominios=_congelar(
        {
            Dominio.DESCONEXAO_REJEICAO: (
                Esquema.PRIVACAO_EMOCIONAL,
                Esquema.ABANDONO,
                Esquema.DESCONFIANCA,
                Esquema.ISOLAMENTO_SOCIAL,
                Esquema.DEFECTIVIDADE,
            ),
            Dominio.AUTONOMIA_DESEMPENHO: (
                Esquema.DEPENDENCIA,
                Esquema.VULNERABILIDADE,
                Esquema.EMARANHAMENTO,
                Esquema.FRACASSO,
            ),
            Dominio.LIMITES_PREJUDICADOS: (
                Esquema.ARROGO,
                Esquema.AUTOCONTROLE,
            ),
            Dominio.ORIENTACAO_OUTRO: (
                Esquema.SUBJUGACAO,
                Esquema.AUTOSSACRIFICIO,
                Esquema.BUSCA_APROVACAO,
            ),
            Dominio.SUPERVIGILANCIA_INIBICAO: (
                Esquema.NEGATIVIDADE,
                Esquema.INIBICAO_EMOCIONAL,
                Esquema.PADROES_INFLEXIVEIS,
                Esquema.POSTURA_PUNITIVA,
            ),
        }
    ),
)

MODELO_QUATRO_DOMINIOS = DefinicaoModelo(
    id=ModeloDominios.QUATRO,
    nome="Quatro domínios",
    fonte="Bach, Lockwood & Young (2018), Tabela 2",
    agregacao=Agregacao.MEDIA_DAS_SUBESCALAS,
    dominios=_congelar(
        {
            Dominio.DESCONEXAO_REJEICAO: (
                Esquema.PRIVACAO_EMOCIONAL,
                Esquema.DESCONFIANCA,
                Esquema.ISOLAMENTO_SOCIAL,
                Esquema.DEFECTIVIDADE,
                Esquema.NEGATIVIDADE,
                Esquema.INIBICAO_EMOCIONAL,
            ),
            Dominio.AUTONOMIA_DESEMPENHO: (
                Esquema.DEPENDENCIA,
                Esquema.VULNERABILIDADE,
                Esquema.EMARANHAMENTO,
                Esquema.FRACASSO,
                Esquema.ABANDONO,
                Esquema.SUBJUGACAO,
            ),
            Dominio.LIMITES_PREJUDICADOS: (
                Esquema.ARROGO,
                Esquema.AUTOCONTROLE,
                Esquema.BUSCA_APROVACAO,
            ),
            Dominio.RESPONSABILIDADE_PADROES: (
                Esquema.AUTOSSACRIFICIO,
                Esquema.PADROES_INFLEXIVEIS,
                Esquema.POSTURA_PUNITIVA,
            ),
        }
    ),
)

MODELOS: Mapping[ModeloDominios, DefinicaoModelo] = MappingProxyType(
    {
        MODELO_CINCO_DOMINIOS.id: MODELO_CINCO_DOMINIOS,
        MODELO_QUATRO_DOMINIOS.id: MODELO_QUATRO_DOMINIOS,
    }
)

MODELO_PADRAO = ModeloDominios.CINCO

_QUANTIDADE_ESPERADA = {ModeloDominios.CINCO: 5, ModeloDominios.QUATRO: 4}


def _validar(definicao: DefinicaoModelo) -> None:
    esperado = _QUANTIDADE_ESPERADA[definicao.id]
    if len(definicao.dominios) != esperado:
        raise ValueError(
            f"{definicao.id}: esperados {esperado} domínios, encontrados {len(definicao.dominios)}"
        )

    esquemas = definicao.esquemas()
    if len(esquemas) != len(set(esquemas)):
        raise ValueError(f"{definicao.id}: esquema repetido entre domínios")
    if set(esquemas) != set(Esquema):
        faltando = set(Esquema) - set(esquemas)
        sobrando = set(esquemas) - set(Esquema)
        raise ValueError(
            f"{definicao.id}: cobertura inválida (faltando={faltando}, sobrando={sobrando})"
        )


for _definicao in MODELOS.values():
    _validar(_definicao)


def obter_modelo(modelo: ModeloDominios | str = MODELO_PADRAO) -> DefinicaoModelo:
    """Devolve a definição do modelo, aceitando o identificador como texto."""
    try:
        chave = ModeloDominios(modelo)
    except ValueError as exc:
        disponiveis = ", ".join(m.value for m in ModeloDominios)
        raise ValueError(
            f"modelo de domínios desconhecido: {modelo!r} (disponíveis: {disponiveis})"
        ) from exc
    return MODELOS[chave]
