"""Ponto de entrada da CLI do pesquisador.

A CLI é fina de propósito: formata e delega. Regra de escore não mora aqui —
mora em ``schema_check.domain``. Ver ``docs/05-tecnico/arquitetura.md``.
"""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from rich.console import Console

from schema_check import __version__


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="schema-check",
        description="Coleta e correção de instrumentos de Terapia do Esquema.",
    )
    parser.add_argument("--version", action="version", version=f"schema-check {__version__}")
    parser.add_argument(
        "comando",
        nargs="?",
        default="status",
        choices=("status",),
        help="comando a executar (padrão: status)",
    )
    return parser


def main(argv: Sequence[str] | None = None, console: Console | None = None) -> int:
    """Executa a CLI. Retorna o código de saída."""
    _parser().parse_args(argv)
    console = console or Console()

    console.print(f"[bold]schema-check[/bold] {__version__}")
    console.print("Fase 0 — documentação. Ainda não há coleta nem motor de escore.")
    console.print("[dim]A ferramenta calcula escores. Não emite diagnóstico nem laudo.[/dim]")
    return 0
