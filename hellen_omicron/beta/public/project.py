"""Генератор проекта: идентичность, раскладка, файлы.

Кольцо 2: поведение без сети и без чужих доменов.
"""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

from hellen_omicron.beta.public import templates
from hellen_omicron.psi.contracts.alpha import ROLE_ORDER, Manifest

#: Допустимый домен: строчная латиница, цифры, дефис; начинается с буквы.
DOMAIN_RE = re.compile(r"^[a-z][a-z0-9-]*$")


class ProjectError(RuntimeError):
    """Проект нельзя прочитать или создать."""


def read_manifest(root: Path) -> Manifest:
    """Прочитать `[tool.hellen]`; отсутствие раздела — ошибка, а не догадка."""
    path = root / "pyproject.toml"
    if not path.is_file():
        raise ProjectError(f"нет {path}")
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    section = data.get("tool", {}).get("hellen")
    if not isinstance(section, dict):
        raise ProjectError(f"{path}: нет раздела [tool.hellen]")
    return Manifest(
        name=str(section.get("name", "")),
        domain=str(section.get("domain", "")),
        primary_role=str(section.get("primary_role", "")),
        modules=tuple(str(item) for item in section.get("modules", ())),
        provides=tuple(str(item) for item in section.get("provides", ())),
        consumes=tuple(str(item) for item in section.get("consumes", ())),
    )


def package_name(root: Path) -> str:
    """Имя пакета проекта: единственный каталог `hellen_*` с `__init__.py`."""
    packages = sorted(
        item.name
        for item in root.iterdir()
        if item.is_dir() and item.name.startswith("hellen_") and (item / "__init__.py").is_file()
    )
    if len(packages) != 1:
        raise ProjectError(f"ожидался один пакет hellen_* в корне, найдено: {packages}")
    return packages[0]


def derive_modules(root: Path) -> tuple[str, ...]:
    """Модули, выведенные из дерева: каталог с `__init__.py` внутри пакета."""
    base = root / package_name(root)
    found = [
        item.name
        for item in base.iterdir()
        if item.is_dir() and not item.name.startswith("_") and (item / "__init__.py").is_file()
    ]
    return tuple(sorted(found))


def manifest_problems(root: Path) -> list[str]:
    """Расхождения между манифестом и деревом. Пустой список — всё сходится."""
    manifest = read_manifest(root)
    derived = derive_modules(root)
    problems: list[str] = []

    declared = tuple(sorted(manifest.modules))
    if declared != derived:
        problems.append(f"модули не сходятся: манифест {list(declared)}, дерево {list(derived)}")
    if manifest.primary_role not in derived:
        problems.append(f"primary_role {manifest.primary_role!r} отсутствует в дереве")
    if manifest.name != f"hellen-{manifest.domain}":
        problems.append(f"имя {manifest.name!r} не равно 'hellen-{manifest.domain}'")
    if package_name(root) != f"hellen_{manifest.domain.replace('-', '_')}":
        problems.append(f"пакет {package_name(root)!r} не соответствует домену")
    return problems


def generate_project(
    target: Path,
    domain: str,
    role: str,
    version: str = "0.1.0",
    force: bool = False,
) -> list[Path]:
    """Создать проект в `target`. Возвращает список созданных файлов."""
    if not DOMAIN_RE.match(domain):
        raise ProjectError(f"домен {domain!r}: нужна строчная латиница, цифры и дефис")
    if role not in ROLE_ORDER:
        raise ProjectError(f"роль {role!r}: допустимы {list(ROLE_ORDER)}")
    if target.exists() and any(target.iterdir()) and not force:
        raise ProjectError(f"{target} не пуст (--force, чтобы перезаписать)")

    package = f"hellen_{domain.replace('-', '_')}"
    wanted = set(templates.ALWAYS) | {role}
    modules = [module for module in templates.MODULES if module in wanted]
    files = templates.render(
        dist=f"hellen-{domain}",
        domain=domain,
        package=package,
        role=role,
        modules=modules,
        version=version,
    )

    created: list[Path] = []
    for relative, content in files.items():
        path = target / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        if relative.endswith(".sh"):
            path.chmod(0o755)
        created.append(path)
    return created
