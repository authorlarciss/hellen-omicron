"""Точка входа консольной команды `hellen`.

Тонкий лаунчер: сборка — в psi, работа — в модулях.
"""

from __future__ import annotations

from hellen_omicron.psi.bootstrap import build_application


def main(argv: list[str] | None = None) -> int:
    """Собрать приложение и запустить CLI."""
    return build_application().run(argv)


if __name__ == "__main__":
    raise SystemExit(main())
