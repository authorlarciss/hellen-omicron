"""Содержимое файлов нового проекта.

Кольцо 2: чистые преобразования контекста в текст, без файловой системы.
"""

from __future__ import annotations

#: Порядок колец от поверхности к основанию: так строится layers-контракт.
LAYER_ORDER: tuple[str, ...] = ("psi", "gamma", "epsilon", "delta", "beta", "alpha")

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

.PHONY: install check fmt lint types imports test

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
where = ["src"]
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
src = ["src", "tests"]

[tool.ruff.lint]
select = ["E", "F", "W", "I", "N", "UP", "B", "C4", "SIM"]

[tool.mypy]
python_version = "3.13"
strict = true
mypy_path = ["src"]
show_error_codes = true
pretty = true

[tool.pytest.ini_options]
minversion = "8.0"
addopts = "-ra -q"
testpaths = ["tests"]
pythonpath = ["src"]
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
name = "Public не импортирует _internal"
type = "forbidden"
source_modules = [
__PUBLIC_MODULES__
]
forbidden_modules = [
__INTERNAL_MODULES__
]
"""

README = """# __DIST__

Проект экосистемы Hellenic. Домен — `__DOMAIN__`, пакет — `__PKG__`.

## Роль

`[tool.hellen]` в `pyproject.toml`: основная роль `__ROLE__`, роли из дерева
сверяются с манифестом командой `hellen check .`.

## Правила

- Импорт только вниз по кольцам: поверхность → логика → типы.
- Публичная поверхность пакета принадлежит ровно одному кольцу.
- Рабочий след (заметки, кэш) — в `.hellen/`, он не коммитится.

## Проверка

```bash
uv sync --extra dev
make check          # или: hellen check .
```
"""

LAMBDA_README = """# Решения по проекту

Сюда пишутся ADR: почему сделано именно так. Один файл — одно решение,
менять принятое решение нельзя, можно принять новое и пометить старое
как заменённое.

Нумерация начинается с `0001`.
"""

PACKAGE_INIT = '''"""{dist}: пакет домена `{domain}`."""
'''

MU_INIT = '''"""Публичный API модуля mu: версия пакета."""

__version__ = "{version}"

__all__ = ["__version__"]
'''

ROLE_INIT = '''"""{role}: модуль роли."""
'''

ROLE_PUBLIC_INIT = '''"""{role}: публичная поверхность модуля."""

from __future__ import annotations
'''

TYPES = '''"""Пример типа кольца 0: только объявления, без поведения."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Identity:
    """Идентичность объекта: домен и вид."""

    domain: str
    kind: str
'''

SMOKE_TEST = '''"""Дымовой тест: пакет импортируется, версия читается."""

from __future__ import annotations

from __PKG__.alpha.public.types import Identity
from __PKG__.mu.public import __version__


def test_version() -> None:
    assert __version__


def test_identity() -> None:
    identity = Identity(domain="__DOMAIN__", kind="note")
    assert identity.kind == "note"
'''


def _layers(modules: list[str], package: str) -> str:
    ordered = [module for module in LAYER_ORDER if module in modules]
    return ",\n".join(f'    "{package}.{module}"' for module in ordered)


def _contracts(modules: list[str], package: str) -> str:
    if len(modules) <= 1:
        return ""
    section = IMPORTLINTER_SECTION.replace("__PKG__", package)
    return section + LAYERS_CONTRACT.replace("__LAYERS__", _layers(modules, package))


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
    roles = ", ".join(f'"{module}"' for module in modules)
    files: dict[str, str] = {
        "pyproject.toml": PYPROJECT.replace("__DIST__", dist)
        .replace("__DOMAIN__", domain)
        .replace("__PKG__", package)
        .replace("__ROLE__", role)
        .replace("__ROLES__", roles)
        .replace("__IMPORTLINTER__", _contracts(modules, package)),
        "Makefile": MAKEFILE,
        "README.md": README.replace("__DIST__", dist)
        .replace("__DOMAIN__", domain)
        .replace("__PKG__", package)
        .replace("__ROLE__", role),
        ".gitignore": GITIGNORE,
        "lambda/README.md": LAMBDA_README,
        f"src/{package}/__init__.py": PACKAGE_INIT.format(dist=dist, domain=domain),
        f"src/{package}/py.typed": "",
        f"src/{package}/mu/__init__.py": ROLE_INIT.format(role="mu"),
        f"src/{package}/mu/public/__init__.py": MU_INIT.format(version=version),
        f"src/{package}/alpha/__init__.py": ROLE_INIT.format(role="alpha"),
        f"src/{package}/alpha/public/__init__.py": ROLE_PUBLIC_INIT.format(role="alpha"),
        f"src/{package}/alpha/public/types.py": TYPES,
        "tests/test_smoke.py": SMOKE_TEST.replace("__PKG__", package).replace("__DOMAIN__", domain),
    }
    for module in modules:
        if module == "alpha":
            continue
        files[f"src/{package}/{module}/__init__.py"] = ROLE_INIT.format(role=module)
        files[f"src/{package}/{module}/public/__init__.py"] = ROLE_PUBLIC_INIT.format(role=module)
    return files
