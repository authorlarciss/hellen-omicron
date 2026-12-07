"""Манифест: чтение, вывод модулей из дерева, расхождения."""

from __future__ import annotations

from pathlib import Path

import pytest

from hellen_omicron.beta.public.project import (
    ProjectError,
    derive_modules,
    generate_project,
    manifest_problems,
    read_manifest,
)

EXPECTED = (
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


def _project(tmp_path: Path, role: str = "beta") -> Path:
    generate_project(tmp_path / "probe", domain="probe", role=role)
    return tmp_path / "probe"


def test_manifest_read(tmp_path: Path) -> None:
    manifest = read_manifest(_project(tmp_path))
    assert manifest.name == "hellen-probe"
    assert manifest.domain == "probe"
    assert manifest.primary_role == "beta"
    assert manifest.modules == EXPECTED


def test_modules_come_from_tree(tmp_path: Path) -> None:
    assert derive_modules(_project(tmp_path)) == tuple(sorted(EXPECTED))


def test_role_does_not_change_skeleton(tmp_path: Path) -> None:
    """Роль влияет на primary_role, а не на состав модулей."""
    alpha = read_manifest(_project(tmp_path / "a", role="alpha"))
    gamma = read_manifest(_project(tmp_path / "g", role="gamma"))
    assert alpha.modules == gamma.modules == EXPECTED
    assert alpha.primary_role == "alpha"
    assert gamma.primary_role == "gamma"


def test_manifest_matches_tree(tmp_path: Path) -> None:
    assert manifest_problems(_project(tmp_path)) == []


def test_manifest_divergence_is_reported(tmp_path: Path) -> None:
    root = _project(tmp_path)
    path = root / "pyproject.toml"
    text = path.read_text(encoding="utf-8")
    path.write_text(text.replace('"beta", ', ""), encoding="utf-8")
    problems = manifest_problems(root)
    assert problems and "модули не сходятся" in problems[0]


def test_missing_manifest(tmp_path: Path) -> None:
    with pytest.raises(ProjectError):
        read_manifest(tmp_path)
