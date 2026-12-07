"""Типы манифеста проекта Hellenic.

Кольцо 0: только объявления, никакого поведения и ввода-вывода.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class Role(StrEnum):
    """Роль модуля внутри пакета.

    Роль — это кольцо, которому принадлежит публичная поверхность модуля.
    Порядок объявления = порядок колец снизу вверх: импорт разрешён только
    вниз, к более раннему кольцу.
    """

    ALPHA = "alpha"
    BETA = "beta"
    DELTA = "delta"
    EPSILON = "epsilon"
    GAMMA = "gamma"
    IOTA = "iota"
    PSI = "psi"


#: Роли в порядке колец. `mu` и `zeta` ролями не считаются.
ROLE_ORDER: tuple[str, ...] = tuple(role.value for role in Role)


@dataclass(frozen=True)
class Manifest:
    """Раздел `[tool.hellen]` из `pyproject.toml`."""

    name: str
    domain: str
    primary_role: str
    roles: tuple[str, ...]
    provides: tuple[str, ...] = ()
    consumes: tuple[str, ...] = ()
