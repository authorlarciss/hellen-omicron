"""Точка входа консольной команды `hellen`.

Тонкий лаунчер: вся работа — в кольцах beta и gamma.
"""

from __future__ import annotations

from hellen_omicron.gamma.public.cli import run


def main(argv: list[str] | None = None) -> int:
    """Запустить CLI и вернуть код выхода."""
    return run(argv)


if __name__ == "__main__":
    raise SystemExit(main())
