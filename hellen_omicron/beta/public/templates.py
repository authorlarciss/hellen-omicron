"""Содержимое файлов нового проекта.

Кольцо 2: чистые преобразования контекста в текст, без файловой системы.

Архитектура — модульная, как в BaseLar (ADR-0009 «модуль — не слой»):
модули независимы, иерархии между ними нет, связи — только через
`psi/contracts`. Пси — композиционный корень и не следует паттерну
`public/_internal`: он структурирован по ролям.
"""

from __future__ import annotations

#: Модульная роль проекта (одна) плюс запрошенные модули.
MODULES: tuple[str, ...] = (
    "alpha",
    "beta",
    "delta",
    "epsilon",
    "gamma",
    "iota",
    "mu",
    "sigma",
    "zeta",
    "psi",
)

#: Модули каркаса: есть в каждом проекте, как в BaseLar.
ALWAYS: tuple[str, ...] = MODULES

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
license = "MIT"
license-files = ["LICENSE"]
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

# Манифест модуля: модули выводятся из дерева и сверяются с этим списком.
[tool.hellen]
name = "__DIST__"
domain = "__DOMAIN__"
primary_role = "__ROLE__"
modules = [__MODULES__]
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

IMPORTLINTER_HEAD = """
[tool.importlinter]
root_package = "__PKG__"
include_external_packages = false
"""

INDEPENDENCE = """
[[tool.importlinter.contracts]]
name = "Модули независимы"
type = "independence"
modules = [
__MODULES__
]
ignore_imports = [
__CONTRACT_EDGES__
]
unmatched_ignore_imports_alerting = "error"
"""

PSI_INTERNAL = """
[[tool.importlinter.contracts]]
name = "Psi и main не импортируют _internal напрямую"
type = "forbidden"
source_modules = [
    "__PKG__.psi",
    "__PKG__.main",
]
forbidden_modules = [
__INTERNAL_MODULES__
]
allow_indirect_imports = true
"""

PUBLIC_INTERNAL = """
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
    "__PKG__.sigma.public.resolver -> __PKG__.sigma._internal.setup",
]
unmatched_ignore_imports_alerting = "error"
"""

ZETA_INTERNAL = """
[[tool.importlinter.contracts]]
name = "Zeta._internal не импортируется никем"
type = "forbidden"
source_modules = [
__ALL_MODULES__
]
forbidden_modules = [
    "__PKG__.zeta._internal",
]
"""

MAIN_ONLY_PSI = """
[[tool.importlinter.contracts]]
name = "main импортирует только psi"
type = "forbidden"
source_modules = ["__PKG__.main"]
forbidden_modules = [
__MODULES__
]
allow_indirect_imports = true
"""

LICENSE = """MIT License

Copyright (c) 2026 authorlarciss

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

README = """# __DIST__

Проект экосистемы Hellenic. Домен — `__DOMAIN__`, пакет — `__PKG__`.

## Карта репозитория

| Каталог | Что там |
|---|---|
| `__PKG__/` | модули проекта: `alpha`…`psi` |
| `tau/` | тесты, зеркалят модули |
| `lambda/` | документы и ADR |
| `eta/` | инструменты репозитория |
| `omega/` | релизные артефакты |

Полная карта модулей и правила импорта — `lambda/ARCHITECTURE.md`.

## Проверка

```bash
uv sync --extra dev
make check          # или: hellen check .
```
"""

ARCHITECTURE = """# Архитектура проекта

## Модули

Проект состоит из независимых модулей. Каждый модуль — самодостаточная
единица с публичным API и приватной реализацией. **Иерархии зависимостей
между модулями нет** (ADR-0009: модуль — не слой).

| Модуль | Роль |
|---|---|
| `alpha` | фундаментальные типы (алфавит проекта) |
| `beta` | бизнес-логика: процессы, правила |
| `gamma` | внешнее представление: CLI, HTTP, бот |
| `delta` | адаптеры: реализации портов |
| `epsilon` | независимые стабильные сервисы |
| `zeta` | эксперименты и легаси (особый модуль) |
| `iota` | утилиты |
| `sigma` | журналирование и метрики |
| `mu` | метаданные проекта (версия) |
| `psi` | композиционный корень: контракты, bootstrap, Application |

Корневые каталоги: `tau` — тесты, `lambda` — документация и ADR,
`eta` — инструменты разработки, `omega` — сборка и релиз.

## Структура модуля

    __PKG__/<module>/
    ├── __init__.py      # указатель на public/
    ├── public/          # публичный API: __init__, types, interfaces, resolver
    └── _internal/       # приватная реализация

`public/__init__.py` — единственное место, где объявлено, что модуль
показывает наружу. `_internal/` не упоминается в нём никогда; исключение —
`public/resolver.py`, которому разрешён доступ к реализации.

## Как модули общаются

**Только через `psi/contracts/<module>.py`.** Модуль не импортирует другой
модуль напрямую — ни `public`, ни тем более `_internal`. Контракт
реэкспортирует публичный API модуля, и именно его берут остальные:

    from __PKG__.psi.contracts.alpha import Identity

Это проверяет `import-linter`: контракт `Модули независимы`.

Контракты импортируются **подмодулями**, а не через агрегат:
`psi/contracts/__init__.py` намеренно пуст, иначе получается цикл
импортов при первом же обращении.

## Psi — композиционный корень

Psi не следует паттерну `public/_internal`: `public` и `_internal` — две
половины одной границы, а у psi границы нет. Он структурирован по ролям:

- `psi/contracts/` — публичный API модулей для всех остальных;
- `psi/bootstrap/` — сборка приложения (публично для `main.py`);
- `psi/application.py` — базовый `Application`;
- `psi/context.py` — DI-контейнер;
- `psi/interfaces.py` — `IApplication`.

Правило: psi знает всех, его не знает никто. Импорт `psi` из модуля —
ошибка проектирования, а не неудобство.

## Zeta — особый модуль

| Папка | Что содержит | Импортируемо |
|---|---|---|
| `zeta/public/` | легаси, на которое можно ссылаться для отладки | да, через контракт |
| `zeta/_internal/` | эксперименты, прототипы | **никогда** |

Код из `zeta.public` при рефакторинге переносится в `beta`, `delta` или
`epsilon`, либо удаляется. Zeta — временное пристанище, а не свалка.

## Чего здесь нет

`alpha` не хранит состояние, `beta` не печатает в консоль, `gamma` не
содержит логики, `delta` не знает доменных правил. Как только это правило
нарушено, появляется второй psi — и его уже нельзя проверить.
"""

AGENTS = """# AGENTS — правила проекта

Короткая версия общих правил. Полные — в соседнем `hellen-docs/AGENTS.md`,
если он есть рядом.

## 1. Модули независимы

`alpha`…`psi` не образуют иерархию: модуль не импортирует другой модуль
напрямую. Связи — только через `psi/contracts/<module>.py`. Проверяется
контрактом «Модули независимы» (`import-linter`).

## 2. Каркас полный

Все десять модулей есть всегда. Не удаляй модуль «за ненадобностью»:
оставь docstring и объясни роль в `lambda/ARCHITECTURE.md`.

## 3. public / _internal

Публичное — через `public/__init__.py` с явным реэкспортом `X as X`.
Внутреннее — в `_internal/`, снаружи не импортируется. Единственное
исключение — `public/resolver.py`.

## 4. Тесты зеркалят модули

`tau/<module>/test_*.py`. Новый код — новый тест в каталоге своего модуля.

## 5. Перед словом «готово»

```bash
make check          # или: hellen check .
```

Красный прогон — не «мелочь», а незавершённая работа.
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
дерева: только так видно, что `py.typed` и прочие данные пакета действительно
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
uv run --isolated --no-project --with "$wheel" \\
    python -c "import __PKG__, sys; print(__PKG__.__version__, sys.version.split()[0])"
"""

PACKAGE_INIT = '''"""__DIST__: пакет домена `__DOMAIN__`."""

from __PKG__.psi.contracts.mu import __version__ as __version__

__all__ = ["__version__"]
'''

MU_INIT = '''"""Публичный API модуля mu: версия пакета."""

__version__ = "{version}"

__all__ = ["__version__"]
'''

MODULE_INIT = '"""{module}: модуль проекта."""\n'

MODULE_PUBLIC_INIT = (
    '"""{module}: публичная поверхность модуля."""\n\nfrom __future__ import annotations\n'
)

MODULE_INTERNAL_INIT = '"""{module}: внутренняя часть модуля. Снаружи не импортируется."""\n'

ALPHA_PUBLIC_INIT = '''"""Публичный API модуля alpha."""

from __PKG__.alpha.public.types import Identity as Identity

__all__ = ["Identity"]
'''

SIGMA_PUBLIC_INIT = '''"""Публичный API модуля sigma."""

from __PKG__.sigma.public.api import get_logger as get_logger
from __PKG__.sigma.public.config import LoggingConfig as LoggingConfig
from __PKG__.sigma.public.resolver import setup_logging as setup_logging

__all__ = ["LoggingConfig", "get_logger", "setup_logging"]
'''

BETA_PUBLIC_INIT = '''"""Публичный API модуля beta."""

from __PKG__.beta.public.service import describe as describe

__all__ = ["describe"]
'''

GAMMA_PUBLIC_INIT = '''"""Публичный API модуля gamma."""

from __PKG__.gamma.public.cli import main as main

__all__ = ["main"]
'''

IOTA_PUBLIC_INIT = '''"""Публичный API модуля iota."""

from __PKG__.iota.public.text import clamp as clamp

__all__ = ["clamp"]
'''

ALPHA_TYPES = '''"""Типы кольца объявлений: только данные, без поведения."""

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

DELTA_PUBLIC = '''"""Реализации портов: адаптеры к внешнему миру.

Файлы, БД, сеть. Доменных правил здесь нет — правила в beta.
"""

from __future__ import annotations
'''

EPSILON_PUBLIC = '''"""Независимые стабильные сервисы.

Отдельный процесс, не библиотека: то, что нельзя тащить в основной пакет.
"""

from __future__ import annotations
'''

ZETA_PUBLIC = '''"""Легаси, на которое можно ссылаться для отладки.

Код отсюда при рефакторинге переносится в beta, delta или epsilon — либо
удаляется. Это временное пристанище, а не постоянное место.
"""

from __future__ import annotations
'''

ZETA_INTERNAL_INIT = '''"""Эксперименты и прототипы.

Никто не импортирует этот модуль — ни другой модуль, ни psi. Если код
перестал быть экспериментом, он переезжает в public и получает контракт.
"""
'''

PSI_CONTRACTS = '''"""Контракты модулей для остальных.

Импортируются подмодулями: `psi.contracts.alpha`, `psi.contracts.beta`.
Агрегата здесь нет намеренно: `from . import alpha, beta, ...` в этом файле
создаёт цикл импортов при первом же обращении из модуля.
"""

from __future__ import annotations
'''

PSI_CONTRACT_MODULE = '''"""Контракт {module} для внешнего использования."""

{imports}
'''

PSI_CONTEXT = '''"""Контекст приложения — DI-контейнер."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Context:
    """Хранит созданные экземпляры модулей и общие данные."""

    registry: dict[str, Any] = field(default_factory=dict)

    def register(self, name: str, instance: Any) -> None:
        """Зарегистрировать экземпляр под именем."""
        self.registry[name] = instance

    def resolve(self, name: str) -> Any:
        """Получить экземпляр по имени."""
        if name not in self.registry:
            raise KeyError(f"'{name}' не зарегистрирован в Context")
        return self.registry[name]
'''

PSI_INTERFACES = '''"""Интерфейс приложения."""

from __future__ import annotations

from typing import Protocol


class IApplication(Protocol):
    """Всё, что нужно от приложения: запуск."""

    def run(self) -> None: ...
'''

PSI_APPLICATION = '''"""Базовая реализация IApplication."""

from __future__ import annotations

__IMPORTS__

logger = get_logger(__name__)


class Application:
    """Приложение с DI-контекстом.

    В конкретном проекте наследуется и переопределяет `run`.
    """

    def __init__(self, context: Context) -> None:
        self.context = context

    def run(self, argv: list[str] | None = None) -> int:
        """Запуск проекта. В каркасе — версия, с модулем gamma — командная строка."""
        logger.info("application started, version=%s", __version__)
__CLI_BODY__
'''

PSI_BOOTSTRAP = '''"""Сборка приложения: единственное место, где модули соединяются."""

from __future__ import annotations

from __PKG__.psi.application import Application
from __PKG__.psi.context import Context
from __PKG__.psi.contracts.sigma import LoggingConfig, setup_logging


def build_application(level: str = "INFO") -> Application:
    """Собрать приложение: контекст и журналирование."""
    context = Context()
    setup_logging(LoggingConfig(level=level))
    return Application(context)


__all__ = ["build_application"]
'''

MAIN = '''"""Точка входа."""

from __future__ import annotations

from __PKG__.psi.bootstrap import build_application


def main() -> None:
    """Запустить приложение."""
    build_application().run()


if __name__ == "__main__":
    main()
'''

BETA_SERVICE = '''"""Логика модуля: чистые функции без ввода-вывода."""

from __future__ import annotations

from __PKG__.psi.contracts.alpha import Identity


def describe(identity: Identity) -> str:
    """Короткое описание объекта: домен и вид через двоеточие."""
    return f"{identity.domain}:{identity.kind}"
'''

GAMMA_CLI = '''"""Внешнее представление: командная строка. Логики здесь нет."""

from __future__ import annotations

import sys

from __PKG__.psi.contracts.mu import __version__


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

IOTA_TEXT = '''"""Утилиты: чистые функции без домена."""

from __future__ import annotations


def clamp(value: int, low: int, high: int) -> int:
    """Ограничить значение отрезком."""
    return max(low, min(value, high))
'''

DELTA_PORT = '''"""Реализации портов: адаптеры к внешнему миру.

Здесь живут файлы, БД, сеть. Доменных правил нет: правила — в beta.
"""

from __future__ import annotations
'''

EPSILON_SERVICE = '''"""Независимые стабильные сервисы.

Отдельный процесс, не библиотека: сюда попадает то, что нельзя тащить
в основной пакет.
"""

from __future__ import annotations
'''

TAU_TYPES = '''"""tau/alpha: типы."""

from __future__ import annotations

from __PKG__.psi.contracts.alpha import Identity


def test_identity() -> None:
    identity = Identity(domain="__DOMAIN__", kind="note")
    assert identity.kind == "note"
'''

TAU_VERSION = '''"""tau/mu: версия пакета читается из контракта и с корня пакета."""

from __future__ import annotations

import __PKG__
from __PKG__.psi.contracts.mu import __version__


def test_version() -> None:
    assert __version__


def test_package_root_exports_version() -> None:
    assert __PKG__.__version__ == __version__
'''

TAU_SIGMA = '''"""tau/sigma: журналирование настраивается и работает."""

from __future__ import annotations

import logging

from __PKG__.psi.contracts.sigma import LoggingConfig, get_logger, setup_logging


def test_get_logger_without_setup() -> None:
    assert get_logger("check").name == "__PKG__.check"


def test_setup_sets_level() -> None:
    setup_logging(LoggingConfig(level="DEBUG"))
    assert logging.getLogger("__PKG__").level == logging.DEBUG
'''

TAU_BOOTSTRAP = '''"""tau/psi: сборка соединяет модули."""

from __future__ import annotations

import pytest

from __PKG__.psi.bootstrap import build_application


def test_build_returns_application(capsys: pytest.CaptureFixture[str]) -> None:
    application = build_application()
    assert application.run(["--version"]) == 0
    assert capsys.readouterr().out.strip()
'''

TAU_MODULE = '''"""tau/__MODULE__: публичная поверхность модуля импортируется."""

from __future__ import annotations

import importlib


def test_public_importable() -> None:
    module = importlib.import_module("__PKG__.__MODULE__.public")
    assert module.__doc__
'''

TAU_BETA = '''"""tau/beta: логика модуля."""

from __future__ import annotations

from __PKG__.beta.public.service import describe
from __PKG__.psi.contracts.alpha import Identity


def test_describe() -> None:
    assert describe(Identity(domain="probe", kind="note")) == "probe:note"
'''

TAU_GAMMA = '''"""tau/gamma: внешнее представление."""

from __future__ import annotations

import pytest

from __PKG__.gamma.public.cli import main


def test_version_flag(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--version"]) == 0
    assert capsys.readouterr().out.strip()
'''

TAU_IOTA = '''"""tau/iota: утилиты."""

from __future__ import annotations

from __PKG__.iota.public.text import clamp


def test_clamp() -> None:
    assert clamp(5, 0, 3) == 3
'''

#: Файлы, которые появляются вместе с модулем (сверх каркаса модуля).
MODULE_FILES: dict[str, dict[str, str]] = {
    "beta": {"beta/public/service.py": BETA_SERVICE},
    "gamma": {"gamma/public/cli.py": GAMMA_CLI},
    "iota": {"iota/public/text.py": IOTA_TEXT},
    "delta": {"delta/public/__init__.py": DELTA_PORT},
    "epsilon": {"epsilon/public/__init__.py": EPSILON_SERVICE},
}

MODULE_TESTS: dict[str, dict[str, str]] = {
    "beta": {"tau/beta/test_service.py": TAU_BETA},
    "gamma": {"tau/gamma/test_cli.py": TAU_GAMMA},
    "iota": {"tau/iota/test_text.py": TAU_IOTA},
}

#: Что модуль реэкспортирует в контракте psi.
CONTRACT_EXPORTS: dict[str, tuple[str, ...]] = {
    "alpha": ("Identity",),
    "mu": ("__version__",),
    "sigma": ("LoggingConfig", "get_logger", "setup_logging"),
    "beta": ("describe",),
    "gamma": ("main",),
}


def _application(package: str, domain: str, dist: str) -> str:
    """Application.run: версия и командная строка (модуль gamma есть всегда)."""
    imports = [
        f"from {package}.psi.context import Context",
        f"from {package}.psi.contracts.gamma import main as run_cli",
        f"from {package}.psi.contracts.mu import __version__",
        f"from {package}.psi.contracts.sigma import get_logger",
    ]
    text = _fill(PSI_APPLICATION, package, domain, dist)
    return text.replace("__IMPORTS__", "\n".join(sorted(imports))).replace(
        "__CLI_BODY__", "        return run_cli(argv)"
    )


def _fill(text: str, package: str, domain: str, dist: str) -> str:
    return text.replace("__PKG__", package).replace("__DOMAIN__", domain).replace("__DIST__", dist)


def _contracts(modules: list[str], package: str) -> str:
    """Контракты import-linter: модули независимы, psi — хаб."""
    independent = [module for module in MODULES if module in modules and module != "psi"]
    parts = [IMPORTLINTER_HEAD.replace("__PKG__", package)]

    module_lines = ",\n".join(f'    "{package}.{module}"' for module in independent)
    edges = ",\n".join(
        f'    "{package}.psi.contracts.** -> {package}.{module}.**"'
        for module in independent
        if CONTRACT_EXPORTS.get(module)
    )
    parts.append(
        INDEPENDENCE.replace("__MODULES__", module_lines).replace("__CONTRACT_EDGES__", edges)
    )

    internal_lines = ",\n".join(f'    "{package}.{module}._internal"' for module in independent)
    parts.append(
        PSI_INTERNAL.replace("__PKG__", package).replace("__INTERNAL_MODULES__", internal_lines)
    )

    public_lines = ",\n".join(f'    "{package}.{module}.public"' for module in independent)
    parts.append(
        PUBLIC_INTERNAL.replace("__PKG__", package)
        .replace("__PUBLIC_MODULES__", public_lines)
        .replace("__INTERNAL_MODULES__", internal_lines)
    )

    all_sources = ",\n".join(
        [f'    "{package}.{module}"' for module in independent]
        + [f'    "{package}.psi"', f'    "{package}.main"']
    )
    parts.append(ZETA_INTERNAL.replace("__PKG__", package).replace("__ALL_MODULES__", all_sources))

    parts.append(MAIN_ONLY_PSI.replace("__PKG__", package).replace("__MODULES__", module_lines))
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
    """Собрать файлы проекта: путь → содержимое.

    Каркас полный: все десять модулей есть всегда (как в BaseLar). Роль
    проекта влияет на `primary_role` в манифесте, а не на состав модулей —
    иначе проект с одним модулем некуда расширять.
    """
    module_list = ", ".join(f'"{name}"' for name in MODULES)
    files: dict[str, str] = {
        # --- корень репозитория ---
        "pyproject.toml": _fill(PYPROJECT, package, domain, dist)
        .replace("__ROLE__", role)
        .replace("__MODULES__", module_list)
        .replace("__IMPORTLINTER__", _contracts(list(MODULES), package)),
        "Makefile": MAKEFILE,
        "README.md": _fill(README, package, domain, dist),
        "LICENSE": LICENSE,
        ".gitignore": GITIGNORE,
        "AGENTS.md": AGENTS,
        "lambda/README.md": LAMBDA_README,
        "lambda/ARCHITECTURE.md": _fill(ARCHITECTURE, package, domain, dist),
        "lambda/adr/0000-template.md": ADR_TEMPLATE,
        "eta/README.md": ETA_README,
        "omega/README.md": OMEGA_README,
        "omega/check-wheel.sh": _fill(OMEGA_WHEEL, package, domain, dist),
        # --- пакет ---
        f"{package}/__init__.py": _fill(PACKAGE_INIT, package, domain, dist),
        f"{package}/py.typed": "",
        f"{package}/main.py": _fill(MAIN, package, domain, dist),
        # mu
        f"{package}/mu/__init__.py": MODULE_INIT.format(module="mu"),
        f"{package}/mu/public/__init__.py": MU_INIT.format(version=version),
        f"{package}/mu/_internal/__init__.py": MODULE_INTERNAL_INIT.format(module="mu"),
        # alpha
        f"{package}/alpha/__init__.py": MODULE_INIT.format(module="alpha"),
        f"{package}/alpha/public/__init__.py": _fill(ALPHA_PUBLIC_INIT, package, domain, dist),
        f"{package}/alpha/public/types.py": ALPHA_TYPES,
        f"{package}/alpha/_internal/__init__.py": MODULE_INTERNAL_INIT.format(module="alpha"),
        # sigma
        f"{package}/sigma/__init__.py": MODULE_INIT.format(module="sigma"),
        f"{package}/sigma/public/__init__.py": _fill(SIGMA_PUBLIC_INIT, package, domain, dist),
        f"{package}/sigma/public/config.py": _fill(SIGMA_CONFIG, package, domain, dist),
        f"{package}/sigma/public/interfaces.py": _fill(SIGMA_INTERFACES, package, domain, dist),
        f"{package}/sigma/public/api.py": _fill(SIGMA_API, package, domain, dist),
        f"{package}/sigma/public/resolver.py": _fill(SIGMA_RESOLVER, package, domain, dist),
        f"{package}/sigma/_internal/__init__.py": MODULE_INTERNAL_INIT.format(module="sigma"),
        f"{package}/sigma/_internal/setup.py": _fill(SIGMA_SETUP, package, domain, dist),
        # zeta
        f"{package}/zeta/__init__.py": MODULE_INIT.format(module="zeta"),
        f"{package}/zeta/public/__init__.py": ZETA_PUBLIC,
        f"{package}/zeta/_internal/__init__.py": ZETA_INTERNAL_INIT,
        # delta
        f"{package}/delta/__init__.py": MODULE_INIT.format(module="delta"),
        f"{package}/delta/public/__init__.py": DELTA_PUBLIC,
        f"{package}/delta/_internal/__init__.py": MODULE_INTERNAL_INIT.format(module="delta"),
        # epsilon
        f"{package}/epsilon/__init__.py": MODULE_INIT.format(module="epsilon"),
        f"{package}/epsilon/public/__init__.py": EPSILON_PUBLIC,
        f"{package}/epsilon/_internal/__init__.py": MODULE_INTERNAL_INIT.format(module="epsilon"),
        # iota
        f"{package}/iota/__init__.py": MODULE_INIT.format(module="iota"),
        f"{package}/iota/public/__init__.py": _fill(IOTA_PUBLIC_INIT, package, domain, dist),
        f"{package}/iota/public/text.py": IOTA_TEXT,
        f"{package}/iota/_internal/__init__.py": MODULE_INTERNAL_INIT.format(module="iota"),
        # beta
        f"{package}/beta/__init__.py": MODULE_INIT.format(module="beta"),
        f"{package}/beta/public/__init__.py": _fill(BETA_PUBLIC_INIT, package, domain, dist),
        f"{package}/beta/public/service.py": _fill(BETA_SERVICE, package, domain, dist),
        f"{package}/beta/_internal/__init__.py": MODULE_INTERNAL_INIT.format(module="beta"),
        # gamma
        f"{package}/gamma/__init__.py": MODULE_INIT.format(module="gamma"),
        f"{package}/gamma/public/__init__.py": _fill(GAMMA_PUBLIC_INIT, package, domain, dist),
        f"{package}/gamma/public/cli.py": _fill(GAMMA_CLI, package, domain, dist),
        f"{package}/gamma/_internal/__init__.py": MODULE_INTERNAL_INIT.format(module="gamma"),
        # psi
        f"{package}/psi/__init__.py": MODULE_INIT.format(module="psi"),
        f"{package}/psi/contracts/__init__.py": PSI_CONTRACTS,
        f"{package}/psi/context.py": PSI_CONTEXT,
        f"{package}/psi/interfaces.py": PSI_INTERFACES,
        f"{package}/psi/application.py": _application(package, domain, dist),
        f"{package}/psi/bootstrap/__init__.py": _fill(PSI_BOOTSTRAP, package, domain, dist),
        # --- тесты (tau зеркалит модули) ---
        "tau/__init__.py": '"""Тесты проекта, зеркалят модули."""\n',
    }

    for module in MODULES:
        files[f"tau/{module}/__init__.py"] = f'"""tau/{module}: тесты модуля."""\n'

    files.update(
        {
            "tau/alpha/test_types.py": _fill(TAU_TYPES, package, domain, dist),
            "tau/beta/test_service.py": _fill(TAU_BETA, package, domain, dist),
            "tau/gamma/test_cli.py": _fill(TAU_GAMMA, package, domain, dist),
            "tau/iota/test_text.py": _fill(TAU_IOTA, package, domain, dist),
            "tau/mu/test_version.py": _fill(TAU_VERSION, package, domain, dist),
            "tau/psi/test_bootstrap.py": _fill(TAU_BOOTSTRAP, package, domain, dist),
            "tau/sigma/test_logging.py": _fill(TAU_SIGMA, package, domain, dist),
        }
    )
    for module in ("delta", "epsilon", "zeta"):
        files[f"tau/{module}/test_public.py"] = _fill(TAU_MODULE, package, domain, dist).replace(
            "__MODULE__", module
        )

    for module in MODULES:
        exported = CONTRACT_EXPORTS.get(module, ())
        if not exported:
            continue
        imports = "\n".join(
            f"from {package}.{module}.public import {name} as {name}" for name in exported
        )
        files[f"{package}/psi/contracts/{module}.py"] = PSI_CONTRACT_MODULE.format(
            module=module, imports=imports
        )

    return files
