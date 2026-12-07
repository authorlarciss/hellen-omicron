"""Сборка: единственное место, где модули соединяются."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from hellen_omicron.gamma.public.cli import run
from hellen_omicron.sigma.public.config import LoggingConfig
from hellen_omicron.sigma.public.resolver import setup_logging


@dataclass(frozen=True)
class Context:
    """Собранный контекст приложения."""

    log_level: str
    run: Callable[[list[str] | None], int]


def build(level: str = "INFO") -> Context:
    """Собрать контекст: журналирование и командная строка."""
    setup_logging(LoggingConfig(level=level))
    return Context(log_level=level, run=run)


__all__ = ["Context", "build"]
