from __future__ import annotations

from io import StringIO

import pytest
from rich.console import Console

from schema_check import __version__
from schema_check.entrypoints.cli import main


def _console() -> tuple[Console, StringIO]:
    buffer = StringIO()
    return Console(file=buffer, width=100, no_color=True), buffer


def test_status_imprime_versao_e_limite_de_escopo() -> None:
    console, buffer = _console()

    assert main([], console=console) == 0

    saida = buffer.getvalue()
    assert __version__ in saida
    assert "Não emite diagnóstico nem laudo" in saida


def test_version_imprime_versao(capsys) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--version"])

    assert exc.value.code == 0
    assert __version__ in capsys.readouterr().out
