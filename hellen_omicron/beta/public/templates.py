"""Содержимое файлов нового проекта.

Кольцо 2: чистые преобразования контекста в текст, без файловой системы.

Карта репозитория — греческая, и она полная: даже модули, которых в конкретном
проекте нет, описаны в `lambda/ARCHITECTURE.md`. Каркас всегда один и тот же,
различается только наполнение.
"""

from __future__ import annotations

#: Порядок колец снизу вверх: импорт разрешён только вниз по этому списку.
LAYER_ORDER: tuple[str, ...] = (
    "mu",
    "alpha",
    "sigma",
    "iota",
    "beta",
    "delta",
    "epsilon",
    "gamma",
    "psi",
)

#: Модули каркаса: есть в каждом проекте, независимо от роли.
ALWAYS: tuple[str, ...] = ("mu", "alpha", "sigma", "psi")

#: Порядок ролей в манифесте (совпадает с Role в alpha).
ROLE_ORDER: tuple[str, ...] = ("alpha", "beta", "delta", "epsilon", "gamma", "iota", "psi")

GITIGNORE = """# Python
__pycache__/
*.py[cod]
.venv/
build/
dist/
*.egg-info/

# Инструменты
.mypy_cache/
.pytest_cache/
.ruff_cache/
.coverage
.import_linter_cache/
.cache/

# Среда
.env

# Рабочий след экосистемы: заметки и кэши живут здесь, в git не идут
.hellen/
"""

MAKEFILE = """PY := .venv/bin/python
RUFF := .venv/bin/ruff
MYPY := .venv/bin/mypy
PYTEST := .venv/bin/pytest
LINT_IMPORTS := .venv/bin/lint-imports

.PHONY: install check fmt lint types imports test wheel

install:
\tuv sync --extra dev

check: fmt lint types imports test

fmt:
\t$(RUFF) format --check .
\t$(RUFF) check .

lint:
\t$(RUFF) check .

types:
\t$(MYPY) .

imports:
\t$(LINT_IMPORTS)

test:
\t$(PYTEST)

wheel:
\tsh omega/check-wheel.sh
"""

PYPROJECT = """[build-system]
requires = ["setuptools>=77"]
build-backend = "setuptools.build_meta"

[project]
name = "__DIST__"
dynamic = ["version"]
description = "__DIST__ — проект экосистемы Hellenic"
readme = "README.md"
requires-python = ">=3.13"
dependencies = []

[project.optional-dependencies]
dev = [
    "ruff>=0.6",
    "mypy>=1.10",
    "pytest>=8.0",
    "pytest-cov>=5.0",
    "pytest-asyncio>=0.24",
    "import-linter>=2.0",
]

[tool.setuptools.dynamic]
version = { attr = "__PKG__.mu.public.__version__" }

[tool.setuptools.packages.find]
where = ["."]
include = ["__PKG__*"]

[tool.setuptools.package-data]
"*" = ["py.typed"]

# Манифест модуля: имя = hellen-<домен>, роли сверяются с деревом.
[tool.hellen]
name = "__DIST__"
domain = "__DOMAIN__"
primary_role = "__ROLE__"
roles = [__ROLES__]
provides = []
consumes = []

[tool.ruff]
line-length = 100
target-version = "py313"
src = [".", "tau"]

[tool.ruff.lint]
select = ["E", "F", "W", "I", "N", "UP", "B", "C4", "SIM"]

[tool.ruff.lint.isort]
known-first-party = ["__PKG__"]

[tool.mypy]
python_version = "3.13"
strict = true
mypy_path = ["."]
show_error_codes = true
pretty = true

[tool.pytest.ini_options]
minversion = "8.0"
addopts = "-ra -q"
testpaths = ["tau"]
pythonpath = ["."]
asyncio_mode = "auto"
asyncio_default_fixture_loop_scope = "function"

__IMPORTLINTER__"""

IMPORTLINTER_SECTION = """
[tool.importlinter]
root_package = "__PKG__"
include_external_packages = false
"""

LAYERS_CONTRACT = """
[[tool.importlinter.contracts]]
name = "Импорт только вниз по кольцам"
type = "layers"
layers = [
__LAYERS__
]
"""

PUBLIC_CONTRACT = """
[[tool.importlinter.contracts]]
name = "Public не импортирует _internal (кроме resolver)"
type = "forbidden"
source_modules = [
__PUBLIC_MODULES__
]
forbidden_modules = [
__INTERNAL_MODULES__
]
ignore_imports = [
__RESOLVER_EDGES__
]
"""

README = """# __DIST__

Проект экосистемы Hellenic. Домен — `__DOMAIN__`, пакет — `__PKG__`.

## Карта репозитория

| Каталог | Что там |
|---|---|
| `__PKG__/` | код: роли `alpha`…`psi`, у каждой `public/` и `_internal/` |
| `tau/` | тесты, зеркалят роли |
| `lambda/` | документы и ADR |
| `eta/` | инструменты репозитория |
| `omega/` | релизные артефакты |

Полная карта модулей и правила импорта — `lambda/ARCHITECTURE.md`.

## Роль

`[tool.hellen]` в `pyproject.toml`: основная роль `__ROLE__`. Роли выводятся
из дерева и сверяются с манифестом командой `hellen check .`.

## Проверка

```bash
uv sync --extra dev
make check          # или: hellen check .
```
"""

ARCHITECTURE = """# Архитектура проекта

## Модули

Каркас полный: модуль либо есть в проекте, либо его нет, но роль его описана
здесь. Наличие модуля определяется задачей, а не вкусом.

| Модуль | Что там | Правило |
|---|---|---|
| `alpha` | типы, адреса, провенанс | только объявления; поведения нет |
| `beta` | логика и доменные процессы | без сети и файлов; чистые функции |
| `delta` | реализации портов | адаптеры к внешнему миру: файлы, БД, сеть |
| `epsilon` | тяжёлые независимые сервисы | отдельный процесс, не библиотека |
| `zeta` | эксперименты | не публикуется, в прод не идёт |
| `iota` | утилиты | чистые функции без домена |
| `sigma` | журналирование | настройка логов и доступ к ним |
| `mu` | метаданные | версия пакета |
| `psi` | сборка | единственное место, где модули соединяются |

## Правила

1. **Импорт только вниз:** `psi → gamma → epsilon → delta → beta → iota →
   sigma → alpha → mu`. Обратный импорт запрещён и проверяется `import-linter`.
2. **`public` не импортирует `_internal`.** Единственное исключение —
   `public/resolver.py`: там фабрика, которая собирает внутреннюю реализацию.
3. **`psi` знает всех, его не знает никто.** Если модулю нужен `psi` —
   это ошибка проектирования, а не неудобство.
4. **`tau` зеркалит роли:** по каталогу тестов видно, что покрыто.

## Чего здесь нет

`alpha` не хранит состояние, `beta` не печатает в консоль, `gamma` не содержит
логики, `delta` не знает доменных правил. Как только это правило нарушено,
появляется «второй psi» — и его уже нельзя проверить.
"""

LAMBDA_README = """# Решения по проекту

Сюда пишутся ADR: почему сделано именно так. Один файл — одно решение.
Принятое решение не редактируется: оно либо получает статус «заменено»,
либо рядом появляется новое. Нумерация начинается с `0001`.
"""

ADR_TEMPLATE = """# ADR-0000: шаблон записи

**Статус:** предложено | принято | заменено (ADR-NNNN)
**Дата:** ГГГГ-ММ-ДД

## Контекст

Что вынудило принимать решение: факты, а не мнения.

## Решение

Что именно решено. Одно решение на файл.

## Последствия

Что станет проще, что дороже. Честно, включая цену.

## Альтернативы

Что рассматривали и почему отказались.
"""

ETA_README = """# Инструменты репозитория

Скрипты, которые нужны самому репозиторию, а не продукту: генерация кода,
проверки, миграции. Всё, что попадает в дистрибутив, живёт в пакете.

Правило: если скрипт нужен пользователю продукта — это не `eta`, а модуль.
"""

OMEGA_README = """# Релизные артефакты

Сборка, упаковка, контейнеры, changelog релиза.

`omega/check-wheel.sh` собирает колесо и импортирует пакет **из него**, а не из
дерева: только так видно, что `py.typed` и прочие данные пакета действительн
попали в дистрибутив.
"""

OMEGA_WHEEL = """#!/usr/bin/env sh
# Проверка упаковки: собрать колесо и импортировать пакет из него.
set -eu
cd "$(dirname "$0")/.."
rm -rf dist
uv build --out-dir dist
wheel=$(ls dist/*.whl | head -1)
echo "проверяю $wheel"
uv run --isolated --no-project --with "$wheel" \
    python -c "import __PKG__, sys; print(__PKG__.__version__, sys.version.split()[0])"
"""

PACKAGE_INIT = '''"""{dist}: пакет домена `{domain}`."""
'''

MU_INIT = '''"""Публичный API модуля mu: версия пакета."""

__version__ = "{version}"

__all__ = ["__version__"]
'''

ROLE_INIT = '"""{role}: модуль роли."""\n'

ROLE_PUBLIC_INIT = (
    '"""{role}: публичная поверхность модуля."""\n\nfrom __future__ import annotations\n'
)

ROLE_INTERNAL_INIT = '"""{role}: внутренняя часть модуля. Снаружи не импортируется."""\n'

TYPES = '''"""Типы кольца 0: только объявления, без поведения."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Identity:
    """Идентичность объекта: домен и вид."""

    domain: str
    kind: str
'''

SIGMA_CONFIG = '''"""Настройки журналирования."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class LoggingConfig:
    """Что и как писать в лог."""

    level: str = "INFO"
    format: Literal["text"] = "text"
    stream: Literal["stderr", "stdout"] = "stderr"
'''

SIGMA_INTERFACES = '''"""Порт настройки журналирования."""

from __future__ import annotations

from typing import Protocol

from __PKG__.sigma.public.config import LoggingConfig


class ILoggingSetup(Protocol):
    """Всё, что нужно от настройки логов."""

    def setup(self, config: LoggingConfig) -> None: ...
'''

SIGMA_API = '''"""Публичный API журналирования.

`get_logger` работает всегда, даже без настройки: логи не должны зависеть
от того, успела ли сборка сконфигурировать handlers.
"""

from __future__ import annotations

import logging

__all__ = ["get_logger"]

ROOT = "__PKG__"


def get_logger(name: str) -> logging.Logger:
    """Логгер проекта по имени модуля."""
    if name == ROOT or name.startswith(f"{ROOT}."):
        return logging.getLogger(name)
    return logging.getLogger(f"{ROOT}.{name}")
'''

SIGMA_RESOLVER = '''"""Фабрика настройки журналирования: единственный публичный путь к _internal."""

from __future__ import annotations

from __PKG__.sigma.public.config import LoggingConfig


def setup_logging(config: LoggingConfig) -> None:
    """Настроить корневой логгер проекта."""
    # noinspection PyProtectedMember
    from __PKG__.sigma._internal.setup import LoggingSetup

    LoggingSetup().setup(config)


__all__ = ["setup_logging"]
'''

SIGMA_SETUP = '''"""Реализация ILoggingSetup: handlers корневого логгера проекта."""

from __future__ import annotations

import logging
import sys

from __PKG__.sigma.public.config import LoggingConfig

ROOT = "__PKG__"
FORMAT = "%(asctime)s %(levelname)-7s %(name)s: %(message)s"


class LoggingSetup:
    """Идемпотентная настройка корневого логгера."""

    def setup(self, config: LoggingConfig) -> None:
        """Заменить handlers, не дублируя их при повторном вызове."""
        root = logging.getLogger(ROOT)
        for handler in list(root.handlers):
            root.removeHandler(handler)
        stream = sys.stderr if config.stream == "stderr" else sys.stdout
        handler = logging.StreamHandler(stream)
        handler.setFormatter(logging.Formatter(FORMAT))
        root.addHandler(handler)
        root.setLevel(config.level)
        root.propagate = False


__all__ = ["LoggingSetup"]
'''

PSI_CONTRACTS = '''"""Контракты между модулями.

Единственное место, куда модулю разрешено смотреть «вверх»: если beta нужно
что-то из gamma, это ошибка слоёв, а не повод импортировать. Здесь живут
только те контракты, которые действительно пересекают кольца.
"""

from __future__ import annotations
'''

PSI_BOOTSTRAP = '''"""Сборка: единственное место, где модули соединяются."""

from __future__ import annotations

from dataclasses import dataclass

from __PKG__.sigma.public.config import LoggingConfig
from __PKG__.sigma.public.resolver import setup_logging


@dataclass(frozen=True)
class Context:
    """Собранный контекст приложения."""

    logging_level: str


def build(level: str = "INFO") -> Context:
    """Собрать контекст: сейчас это только журналирование."""
    setup_logging(LoggingConfig(level=level))
    return Context(logging_level=level)


__all__ = ["Context", "build"]
'''

BETA_SERVICE = '''"""Логика кольца 2: чистые функции без ввода-вывода."""

from __future__ import annotations

from __PKG__.alpha.public.types import Identity


def describe(identity: Identity) -> str:
    """Короткое описание объекта: домен и вид через двоеточие."""
    return f"{identity.domain}:{identity.kind}"
'''

GAMMA_CLI = '''"""Поверхность кольца 4: командная строка. Логики здесь нет."""

from __future__ import annotations

import sys

from __PKG__.mu.public import __version__


def main(argv: list[str] | None = None) -> int:
    """Напечатать версию проекта."""
    args = sys.argv[1:] if argv is None else argv
    if args and args[0] in {"-v", "--version"}:
        print(__version__)
        return 0
    print("использование: __DIST__ --version")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
'''

TAU_TYPES = '''"""tau/alpha: типы кольца 0."""

from __future__ import annotations

from __PKG__.alpha.public.types import Identity


def test_identity() -> None:
    identity = Identity(domain="__DOMAIN__", kind="note")
    assert identity.kind == "note"
'''

TAU_VERSION = '''"""tau/mu: версия пакета читается."""

from __future__ import annotations

from __PKG__.mu.public import __version__


def test_version() -> None:
    assert __version__
'''

TAU_SIGMA = '''"""tau/sigma: журналирование настраивается и работает."""

from __future__ import annotations

import logging

from __PKG__.sigma.public.api import get_logger
from __PKG__.sigma.public.config import LoggingConfig
from __PKG__.sigma.public.resolver import setup_logging


def test_get_logger_without_setup() -> None:
    assert get_logger("check").name == "__PKG__.check"


def test_setup_sets_level() -> None:
    setup_logging(LoggingConfig(level="DEBUG"))
    assert logging.getLogger("__PKG__").level == logging.DEBUG
'''

TAU_PSI = '''"""tau/psi: сборка соединяет модули."""

from __future__ import annotations

from __PKG__.psi.public.build import build


def test_build_returns_context() -> None:
    context = build(level="INFO")
    assert context.logging_level == "INFO"
'''

TAU_ROLE = '''"""tau/__ROLE__: публичная поверхность роли импортируется."""

from __future__ import annotations

import importlib


def test_public_importable() -> None:
    module = importlib.import_module("__PKG__.__ROLE__.public")
    assert module.__doc__
'''

TAU_BETA = '''"""tau/beta: логика кольца 2."""

from __future__ import annotations

from __PKG__.alpha.public.types import Identity
from __PKG__.beta.public.service import describe


def test_describe() -> None:
    assert describe(Identity(domain="probe", kind="note")) == "probe:note"
'''

TAU_GAMMA = '''"""tau/gamma: поверхность кольца 4."""

from __future__ import annotations

import pytest

from __PKG__.gamma.public.cli import main


def test_version_flag(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--version"]) == 0
    assert capsys.readouterr().out.strip()
'''

#: Содержимое модулей, которые генерируются по запросу.
MODULE_FILES: dict[str, dict[str, str]] = {
    "beta": {"beta/public/service.py": BETA_SERVICE},
    "gamma": {"gamma/public/cli.py": GAMMA_CLI},
}

#: Тесты ролей, у которых есть что проверять.
MODULE_TESTS: dict[str, dict[str, str]] = {
    "beta": {"tau/beta/test_service.py": TAU_BETA},
    "gamma": {"tau/gamma/test_cli.py": TAU_GAMMA},
}


def _fill(text: str, package: str, domain: str, dist: str) -> str:
    return text.replace("__PKG__", package).replace("__DOMAIN__", domain).replace("__DIST__", dist)


def _layers(modules: list[str], package: str) -> str:
    ordered = [module for module in reversed(LAYER_ORDER) if module in modules]
    return ",\n".join(f'    "{package}.{module}"' for module in ordered)


def _contracts(modules: list[str], package: str) -> str:
    """Контракты import-linter: слои и граница public/_internal."""
    section = IMPORTLINTER_SECTION.replace("__PKG__", package)
    parts = [section, LAYERS_CONTRACT.replace("__LAYERS__", _layers(modules, package))]
    public = ",\n".join(f'    "{package}.{module}.public"' for module in modules)
    internal = ",\n".join(f'    "{package}.{module}._internal"' for module in modules)
    edges = [f'    "{package}.sigma.public.resolver -> {package}.sigma._internal.setup"']
    parts.append(
        PUBLIC_CONTRACT.replace("__PUBLIC_MODULES__", public)
        .replace("__INTERNAL_MODULES__", internal)
        .replace("__RESOLVER_EDGES__", ",\n".join(edges))
    )
    return "".join(parts)


def render(
    *,
    dist: str,
    domain: str,
    package: str,
    role: str,
    modules: list[str],
    version: str,
) -> dict[str, str]:
    """Собрать файлы проекта: путь → содержимое."""
    roles = ", ".join(f'"{name}"' for name in ROLE_ORDER if name in modules)
    files: dict[str, str] = {
        "pyproject.toml": _fill(PYPROJECT, package, domain, dist)
        .replace("__ROLE__", role)
        .replace("__ROLES__", roles)
        .replace("__IMPORTLINTER__", _contracts(modules, package)),
        "Makefile": MAKEFILE,
        "README.md": _fill(README, package, domain, dist).replace("__ROLE__", role),
        ".gitignore": GITIGNORE,
        "lambda/README.md": LAMBDA_README,
        "lambda/ARCHITECTURE.md": ARCHITECTURE,
        "lambda/adr/0000-template.md": ADR_TEMPLATE,
        "eta/README.md": ETA_README,
        "omega/README.md": OMEGA_README,
        "omega/check-wheel.sh": _fill(OMEGA_WHEEL, package, domain, dist),
        f"{package}/__init__.py": _fill(PACKAGE_INIT, package, domain, dist),
        f"{package}/py.typed": "",
        f"{package}/mu/__init__.py": ROLE_INIT.format(role="mu"),
        f"{package}/mu/public/__init__.py": MU_INIT.format(version=version),
        f"{package}/mu/_internal/__init__.py": ROLE_INTERNAL_INIT.format(role="mu"),
        f"{package}/alpha/__init__.py": ROLE_INIT.format(role="alpha"),
        f"{package}/alpha/public/__init__.py": ROLE_PUBLIC_INIT.format(role="alpha"),
        f"{package}/alpha/public/types.py": TYPES,
        f"{package}/alpha/_internal/__init__.py": ROLE_INTERNAL_INIT.format(role="alpha"),
        f"{package}/sigma/__init__.py": ROLE_INIT.format(role="sigma"),
        f"{package}/sigma/public/__init__.py": ROLE_PUBLIC_INIT.format(role="sigma"),
        f"{package}/sigma/public/config.py": _fill(SIGMA_CONFIG, package, domain, dist),
        f"{package}/sigma/public/interfaces.py": _fill(SIGMA_INTERFACES, package, domain, dist),
        f"{package}/sigma/public/api.py": _fill(SIGMA_API, package, domain, dist),
        f"{package}/sigma/public/resolver.py": _fill(SIGMA_RESOLVER, package, domain, dist),
        f"{package}/sigma/_internal/__init__.py": ROLE_INTERNAL_INIT.format(role="sigma"),
        f"{package}/sigma/_internal/setup.py": _fill(SIGMA_SETUP, package, domain, dist),
        f"{package}/psi/__init__.py": ROLE_INIT.format(role="psi"),
        f"{package}/psi/public/__init__.py": ROLE_PUBLIC_INIT.format(role="psi"),
        f"{package}/psi/public/build.py": _fill(PSI_BOOTSTRAP, package, domain, dist),
        f"{package}/psi/_internal/__init__.py": ROLE_INTERNAL_INIT.format(role="psi"),
        f"{package}/psi/contracts/__init__.py": PSI_CONTRACTS,
        "tau/__init__.py": '"""Тесты проекта, зеркалят роли."""\n',
        "tau/alpha/__init__.py": '"""tau/alpha: типы."""\n',
        "tau/alpha/test_types.py": _fill(TAU_TYPES, package, domain, dist),
        "tau/mu/__init__.py": '"""tau/mu: версия."""\n',
        "tau/mu/test_version.py": _fill(TAU_VERSION, package, domain, dist),
        "tau/sigma/__init__.py": '"""tau/sigma: журналирование."""\n',
        "tau/sigma/test_logging.py": _fill(TAU_SIGMA, package, domain, dist),
        "tau/psi/__init__.py": '"""tau/psi: сборка."""\n',
        "tau/psi/test_bootstrap.py": _fill(TAU_PSI, package, domain, dist),
    }
    for module in modules:
        if module in {"mu", "alpha", "sigma", "psi"}:
            continue
        files[f"{package}/{module}/__init__.py"] = ROLE_INIT.format(role=module)
        files[f"{package}/{module}/public/__init__.py"] = ROLE_PUBLIC_INIT.format(role=module)
        files[f"{package}/{module}/_internal/__init__.py"] = ROLE_INTERNAL_INIT.format(role=module)
        files[f"tau/{module}/__init__.py"] = f'"""tau/{module}: тесты роли."""\n'
        for path, text in MODULE_FILES.get(module, {}).items():
            files[f"{package}/{path}"] = _fill(text, package, domain, dist)
        for path, text in MODULE_TESTS.get(module, {}).items():
            files[path] = _fill(text, package, domain, dist)
        if module not in MODULE_TESTS:
            files[f"tau/{module}/test_public.py"] = _fill(TAU_ROLE, package, domain, dist).replace(
                "__ROLE__", module
            )
    return files
