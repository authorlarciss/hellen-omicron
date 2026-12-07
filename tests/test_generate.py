"""Генерация проекта и его проверка."""

from __future__ import annotations

from pathlib import Path

import pytest

from hellen_omicron.beta.public.check import failed, run_check
from hellen_omicron.beta.public.project import ProjectError, generate_project


def test_generated_files(tmp_path: Path) -> None:
    root = tmp_path / "probe"
    created = generate_project(root, domain="probe", role="beta")
    names = {path.relative_to(root).as_posix() for path in created}
    assert "pyproject.toml" in names
    assert ".gitignore" in names
    assert "src/hellen_probe/mu/public/__init__.py" in names
    assert "src/hellen_probe/alpha/public/types.py" in names
    assert "src/hellen_probe/beta/public/__init__.py" in names
    assert "tests/test_smoke.py" in names


def test_identity_in_generated_project(tmp_path: Path) -> None:
    root = tmp_path / "probe"
    generate_project(root, domain="probe", role="alpha")
    text = (root / "pyproject.toml").read_text(encoding="utf-8")
    assert 'name = "hellen-probe"' in text
    assert "[tool.hellen]" in text
    assert 'roles = ["alpha"]' in text
    assert "layers" not in text  # одна роль — слоёв нет


def test_hellen_is_ignored(tmp_path: Path) -> None:
    root = tmp_path / "probe"
    generate_project(root, domain="probe", role="beta")
    assert ".hellen/" in (root / ".gitignore").read_text(encoding="utf-8")


def test_refuses_non_empty_target(tmp_path: Path) -> None:
    root = tmp_path / "probe"
    root.mkdir()
    (root / "keep.txt").write_text("x", encoding="utf-8")
    with pytest.raises(ProjectError):
        generate_project(root, domain="probe", role="beta")


def test_rejects_bad_domain(tmp_path: Path) -> None:
    with pytest.raises(ProjectError):
        generate_project(tmp_path / "x", domain="Probe!", role="beta")


def test_rejects_unknown_role(tmp_path: Path) -> None:
    with pytest.raises(ProjectError):
        generate_project(tmp_path / "x", domain="probe", role="omega")


def test_check_generated_project_is_green(tmp_path: Path) -> None:
    root = tmp_path / "probe"
    generate_project(root, domain="probe", role="beta")
    steps = run_check(root)
    failures = [(step.name, step.detail) for step in steps if step.status == "fail"]
    assert not failed(steps), failures
