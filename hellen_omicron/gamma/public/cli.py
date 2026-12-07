"""Командная строка `hellen`: создание и проверка проектов.

Кольцо 4: поверхность. Вся работа — в кольце 2.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from hellen_omicron.psi.contracts.beta import (
    ProjectError,
    derive_modules,
    failed,
    generate_project,
    read_manifest,
    run_check,
)
from hellen_omicron.psi.contracts.mu import __version__

EPILOG = """домены: hellen-<домен>; роли: alpha, beta, delta, epsilon, gamma, iota, psi"""


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="hellen", description=EPILOG)
    parser.add_argument("--version", action="version", version=__version__)
    sub = parser.add_subparsers(dest="command", required=True)

    new = sub.add_parser("new", help="создать проект")
    new.add_argument("path", type=Path, help="каталог проекта")
    new.add_argument("--domain", required=True, help="домен: строчная латиница и дефис")
    new.add_argument("--role", default="beta", help="основная роль (по умолчанию beta)")
    new.add_argument("--version", default="0.1.0", help="начальная версия")
    new.add_argument("--force", action="store_true", help="писать в непустой каталог")

    check = sub.add_parser("check", help="проверить проект")
    check.add_argument("path", type=Path, nargs="?", default=Path("."))

    modules = sub.add_parser("modules", help="показать модули из манифеста и из дерева")
    modules.add_argument("path", type=Path, nargs="?", default=Path("."))
    return parser


def _cmd_new(args: argparse.Namespace) -> int:
    created = generate_project(
        target=args.path,
        domain=args.domain,
        role=args.role,
        version=args.version,
        force=args.force,
    )
    print(f"создан проект {args.path} (файлов: {len(created)})")
    for path in created:
        print(f"  + {path.relative_to(args.path)}")
    return 0


def _cmd_check(args: argparse.Namespace) -> int:
    steps = run_check(args.path)
    width = max(len(step.name) for step in steps)
    for step in steps:
        mark = {"ok": "ok  ", "fail": "FAIL", "skip": "skip"}[step.status]
        line = f"  [{mark}] {step.name.ljust(width)}"
        if step.detail:
            line += f" — {step.detail}"
        print(line)
    return 1 if failed(steps) else 0


def _cmd_modules(args: argparse.Namespace) -> int:
    try:
        manifest = read_manifest(args.path)
        derived = derive_modules(args.path)
    except ProjectError as error:
        print(f"ошибка: {error}", file=sys.stderr)
        return 2
    print(
        f"манифест:  {', '.join(manifest.modules) or '—'} (основная роль: {manifest.primary_role})"
    )
    print(f"дерево:    {', '.join(derived) or '—'}")
    return 0 if tuple(sorted(manifest.modules)) == derived else 1


def run(argv: list[str] | None = None) -> int:
    """Точка входа CLI; возвращает код выхода."""
    args = _parser().parse_args(argv)
    handlers = {"new": _cmd_new, "check": _cmd_check, "modules": _cmd_modules}
    try:
        return handlers[args.command](args)
    except ProjectError as error:
        print(f"ошибка: {error}", file=sys.stderr)
        return 2
