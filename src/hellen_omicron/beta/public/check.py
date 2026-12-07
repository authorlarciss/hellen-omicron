"""Проверка проекта: манифест, `.hellen`, линтеры, типы, контракты, тесты.

Кольцо 2: поведение без сети. Внешние инструменты вызываются как процессы;
отсутствующий инструмент — пропуск с пояснением, а не падение.
"""

from __future__ import annotations

import os
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

from hellen_omicron.beta.public.project import ProjectError, manifest_problems

#: Внешние проверки: имя шага и argv. Запускаются в каталоге проекта.
CHECKS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("ruff format", ("ruff", "format", "--check", ".")),
    ("ruff check", ("ruff", "check", ".")),
    ("mypy", ("mypy", ".")),
    ("import-linter", ("lint-imports",)),
    ("pytest", ("pytest", "-q")),
)

#: Предел на один внешний инструмент, секунды.
TIMEOUT = 300


@dataclass(frozen=True)
class Step:
    """Результат одного шага проверки."""

    name: str
    status: str  # ok | fail | skip
    detail: str = ""


def _gitignore_has_hellen(root: Path) -> Step:
    path = root / ".gitignore"
    if not path.is_file():
        return Step(".hellen в .gitignore", "fail", "нет .gitignore")
    if ".hellen" not in path.read_text(encoding="utf-8"):
        return Step(".hellen в .gitignore", "fail", ".hellen/ не игнорируется")
    return Step(".hellen в .gitignore", "ok")


def _manifest(root: Path) -> Step:
    try:
        problems = manifest_problems(root)
    except ProjectError as error:
        return Step("манифест", "fail", str(error))
    if problems:
        return Step("манифест", "fail", "; ".join(problems))
    return Step("манифест", "ok")


def _has_import_contracts(root: Path) -> bool:
    path = root / "pyproject.toml"
    return path.is_file() and "[tool.importlinter]" in path.read_text(encoding="utf-8")


def _run(name: str, argv: tuple[str, ...], root: Path) -> Step:
    if name == "import-linter" and not _has_import_contracts(root):
        return Step(name, "skip", "контрактов нет: одна роль")
    if shutil.which(argv[0]) is None:
        return Step(name, "skip", f"{argv[0]} не установлен")
    env = dict(os.environ)
    src = str(root / "src")
    env["PYTHONPATH"] = src + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    try:
        result = subprocess.run(
            argv,
            cwd=root,
            capture_output=True,
            text=True,
            timeout=TIMEOUT,
            check=False,
            env=env,
        )
    except subprocess.TimeoutExpired:
        return Step(name, "fail", f"таймаут {TIMEOUT} с")
    except OSError as error:  # pragma: no cover - редкий сбой окружения
        return Step(name, "fail", str(error))
    if result.returncode == 0:
        return Step(name, "ok")
    tail = (result.stdout or result.stderr or "").strip().splitlines()[-5:]
    return Step(name, "fail", " | ".join(tail))


def run_check(root: Path) -> list[Step]:
    """Прогнать все проверки проекта; порядок — от дешёвых к дорогим."""
    root = root.resolve()
    steps: list[Step] = [_manifest(root), _gitignore_has_hellen(root)]
    steps.extend(_run(name, argv, root) for name, argv in CHECKS)
    return steps


def failed(steps: list[Step]) -> bool:
    """Есть ли провал (пропуски провалом не считаются)."""
    return any(step.status == "fail" for step in steps)
