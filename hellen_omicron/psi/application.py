"""Базовая реализация IApplication."""

from __future__ import annotations

from hellen_omicron.psi.context import Context
from hellen_omicron.psi.contracts.gamma import run as run_cli
from hellen_omicron.psi.contracts.mu import __version__
from hellen_omicron.psi.contracts.sigma import get_logger

logger = get_logger(__name__)


class Application:
    """Приложение с DI-контекстом: логирование и командная строка."""

    def __init__(self, context: Context) -> None:
        self.context = context

    def run(self, argv: list[str] | None = None) -> int:
        """Запустить CLI; вернуть код выхода."""
        logger.info("hellen %s: старт", __version__)
        return run_cli(argv)
