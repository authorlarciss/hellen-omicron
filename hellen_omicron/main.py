"""Точка входа консольной команды `hellen`.

Тонкий лаунчер: сборка — в psi, работа — в beta и gamma.
"""

from __future__ import annotations

from hellen_omicron.psi.public.build import build


def main(argv: list[str] | None = None) -> int:
    """Собрать приложение и запустить CLI."""
    return build().run(argv)


if __name__ == "__main__":
    raise SystemExit(main())
