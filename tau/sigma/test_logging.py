"""tau/sigma: журналирование настраивается и работает."""

from __future__ import annotations

import logging

from hellen_omicron.sigma.public.api import get_logger
from hellen_omicron.sigma.public.config import LoggingConfig
from hellen_omicron.sigma.public.resolver import setup_logging


def test_get_logger_without_setup() -> None:
    assert get_logger("check").name == "hellen_omicron.check"


def test_setup_sets_level() -> None:
    setup_logging(LoggingConfig(level="DEBUG"))
    assert logging.getLogger("hellen_omicron").level == logging.DEBUG
