"""Документация не должна расходиться с кодом.

Эти тесты — мета-уровень: они проверяют не поведение, а утверждения
в документации и контрактах. Молчаливый дрейф — это баг (см. AGENTS.md §4).
"""

from __future__ import annotations

from pathlib import Path

from hellen_omicron.beta.public import templates
from hellen_omicron.beta.public.project import generate_project


def test_architecture_describes_every_module() -> None:
    """В карте архитектуры есть строка про каждый модуль каркаса."""
    for module in templates.MODULES:
        assert f"`{module}`" in templates.ARCHITECTURE, f"нет строки про {module}"


def test_architecture_does_not_call_modules_layers() -> None:
    """Модуль — не слой: формулировка не должна просочиться обратно."""
    assert "Иерархии зависимостей" in templates.ARCHITECTURE
    assert "модуль — не слой" in templates.ARCHITECTURE.lower()


def test_generated_project_keeps_the_map(tmp_path: Path) -> None:
    root = tmp_path / "probe"
    generate_project(root, domain="probe", role="beta")
    architecture = (root / "lambda/ARCHITECTURE.md").read_text(encoding="utf-8")
    for module in templates.MODULES:
        assert f"`{module}`" in architecture


def test_generated_contracts_are_independence_not_layers(tmp_path: Path) -> None:
    root = tmp_path / "probe"
    generate_project(root, domain="probe", role="beta")
    text = (root / "pyproject.toml").read_text(encoding="utf-8")
    assert 'type = "independence"' in text
    assert 'type = "layers"' not in text


def test_generated_project_has_agents_guide(tmp_path: Path) -> None:
    root = tmp_path / "probe"
    generate_project(root, domain="probe", role="beta")
    guide = (root / "AGENTS.md").read_text(encoding="utf-8")
    assert "psi/contracts" in guide
    assert "tau" in guide
