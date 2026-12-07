"""tau/psi: сборка соединяет модули."""

from __future__ import annotations

from pathlib import Path

from hellen_omicron.psi.bootstrap import build_application


def test_build_returns_application() -> None:
    assert build_application() is not None


def test_application_runs_cli(tmp_path: Path) -> None:
    """Собранное приложение действительно запускает CLI."""
    assert build_application().run(["modules", str(tmp_path)]) == 2
