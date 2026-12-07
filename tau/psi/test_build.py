"""tau/psi: сборка соединяет модули."""

from __future__ import annotations

from pathlib import Path

from hellen_omicron.psi.public.build import build


def test_build_returns_context() -> None:
    context = build(level="INFO")
    assert context.log_level == "INFO"


def test_context_runs_cli(tmp_path: Path) -> None:
    """Собранный контекст действительно запускает CLI."""
    assert build().run(["roles", str(tmp_path)]) == 2
