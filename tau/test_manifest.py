"""Манифест: чтение, вывод ролей из дерева, расхождения."""

from __future__ import annotations

from pathlib import Path

import pytest

from hellen_omicron.beta.public.project import (
    ProjectError,
    derive_roles,
    generate_project,
    manifest_problems,
    read_manifest,
)


def _project(tmp_path: Path, role: str = "beta") -> Path:
    generate_project(tmp_path / "probe", domain="probe", role=role)
    return tmp_path / "probe"


def test_manifest_read(tmp_path: Path) -> None:
    root = _project(tmp_path)
    manifest = read_manifest(root)
    assert manifest.name == "hellen-probe"
    assert manifest.domain == "probe"
    assert manifest.roles == ("alpha", "beta", "psi")


def test_roles_come_from_tree(tmp_path: Path) -> None:
    root = _project(tmp_path)
    assert derive_roles(root) == ("alpha", "beta", "psi")


def test_manifest_matches_tree(tmp_path: Path) -> None:
    assert manifest_problems(_project(tmp_path)) == []


def test_manifest_divergence_is_reported(tmp_path: Path) -> None:
    root = _project(tmp_path)
    path = root / "pyproject.toml"
    path.write_text(
        path.read_text(encoding="utf-8").replace(
            'roles = ["alpha", "beta", "psi"]', 'roles = ["alpha", "psi"]'
        ),
        encoding="utf-8",
    )
    problems = manifest_problems(root)
    assert problems and "роли не сходятся" in problems[0]


def test_missing_manifest(tmp_path: Path) -> None:
    with pytest.raises(ProjectError):
        read_manifest(tmp_path)
