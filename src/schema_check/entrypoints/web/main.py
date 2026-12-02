"""Interface web do pesquisador — NiceGUI.

A camada web é fina de propósito: formata e delega. Regra de escore não mora
aqui — mora em ``schema_check.domain``. Ver ``ARCHITECTURE.md``, seção 6.

A home (`/`) exibe o conteúdo do website gerado pelo MkDocs (documentação do
projeto, estudo, pesquisa, glossário e regras de negócio). Os arquivos estáticos
em ``site/`` são gerados por ``make dist`` (ou pelo estágio ``docs`` da imagem
Docker) e servidos em ``/docs``.
"""

from __future__ import annotations

import os
from pathlib import Path

from nicegui import app, ui

from schema_check import __version__

# Diretório onde o MkDocs escreve o site estático.
# main.py fica em src/schema_check/entrypoints/web/main.py; parents[4] é a raiz do projeto.
SITE_DIR = Path(__file__).resolve().parents[4] / "site"

# Endereço de escuta. 0.0.0.0 atende localhost e a rede local; 127.0.0.1
# atenderia só a própria máquina. A porta precisa ser a mesma publicada pelo
# Docker Compose (dev/compose.yml) e a mesma do Dockerfile.
HOST = os.environ.get("SCHEMA_CHECK_HOST", "0.0.0.0")
PORT = int(os.environ.get("PORT", "47123"))


def _mkdocs_available() -> bool:
    return SITE_DIR.is_dir() and (SITE_DIR / "index.html").exists()


@ui.page("/")
async def home() -> None:
    """Home: exibe o conteúdo do website gerado pelo MkDocs.

    Se o site já foi gerado, redireciona para o ``index.html``. Caso contrário,
    exibe um aviso com o comando que gera a documentação.
    """
    if _mkdocs_available():
        ui.navigate.to("/docs/index.html")
        return

    with ui.column().classes("w-full max-w-2xl mx-auto p-4 gap-4"):
        ui.label(f"schema-check v{__version__}").classes("text-h4 q-mb-md")
        ui.label(
            "Ferramenta de coleta e correção de instrumentos de Terapia do Esquema "
            "para pesquisa de mestrado."
        ).classes("text-subtitle1 q-mb-md")

        with ui.card().classes("w-full q-pa-md"):
            ui.label("Documentação do projeto").classes("text-h6 q-mb-md")
            ui.label(
                "Ainda não foi gerado o website de documentação. "
                "Execute ``make dist`` para gerar o site estático a partir de "
                "``./docs/``."
            ).classes("q-mb-md")
            ui.button(
                "Gerar documentação (make dist)",
                on_click=lambda: ui.notify(
                    "Rode 'make dist' no terminal para gerar o site estático.",
                    type="warning",
                ),
            )

        ui.separator().classes("q-my-md")

        with ui.card().classes("w-full q-pa-md"):
            ui.label("Seções da documentação").classes("text-h6 q-mb-md")
            for secao, descricao, icone in [
                (
                    "Estudo de mestrado",
                    "Contexto, fundamento teórico, instrumentos, pontuação e referências.",
                    "school",
                ),
                (
                    "Pesquisa e ética",
                    "CEP/CONEP, LGPD, TCLE, licenciamento, CFP/SATEPSI, vínculo terapêutico.",
                    "shield_check",
                ),
                ("Glossário", "Termos, siglas e notação usados em todo o projeto.", "book"),
                ("Regras de negócio", "Fase 1 — em preparação.", "clipboard_list"),
            ]:
                with ui.row().classes("w-full items-start q-mb-sm"):
                    ui.icon(icone).classes("text-weight-medium q-ml-sm")
                    ui.label(f"{secao}").classes("text-weight-medium q-ml-sm")
                    ui.label(descricao).classes("text-caption q-ml-sm")


# Serve os arquivos estáticos do MkDocs (CSS, JS, imagens, páginas) em /docs.
if _mkdocs_available():
    app.add_static_files("/docs", str(SITE_DIR))


def run() -> None:
    """Inicializa o servidor web (NiceGUI)."""
    ui.run(
        title="schema-check",
        host=HOST,
        port=PORT,
        reload=False,
        storage_secret="schema-check-research-tool-do-not-use-in-production",
    )


if __name__ == "__main__":
    run()
