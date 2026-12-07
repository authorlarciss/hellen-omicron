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
    for expected in (
        "pyproject.toml",
        ".gitignore",
        "hellen_probe/main.py",
        "lambda/ARCHITECTURE.md",
        "omega/check-wheel.sh",
        "hellen_probe/mu/public/__init__.py",
        "hellen_probe/alpha/public/types.py",
        "hellen_probe/beta/public/service.py",
        "hellen_probe/delta/public/__init__.py",
        "hellen_probe/epsilon/public/__init__.py",
        "hellen_probe/iota/public/text.py",
        "hellen_probe/zeta/public/__init__.py",
        "hellen_probe/sigma/public/resolver.py",
        "hellen_probe/psi/bootstrap/__init__.py",
        "hellen_probe/psi/contracts/alpha.py",
        "tau/beta/test_service.py",
    ):
        assert expected in names


def test_identity_in_generated_project(tmp_path: Path) -> None:
    root = tmp_path / "probe"
    generate_project(root, domain="probe", role="alpha")
    text = (root / "pyproject.toml").read_text(encoding="utf-8")
    assert 'name = "hellen-probe"' in text
    assert "[tool.hellen]" in text
    modules = '"alpha", "beta", "delta", "epsilon", "gamma", "iota", "mu", "sigma", "zeta", "psi"'
    assert f"modules = [{modules}]" in text
    assert 'type = "independence"' in text


def test_modules_do_not_import_each_other(tmp_path: Path) -> None:
    """Связи — только через psi.contracts, а не напрямую."""
    root = tmp_path / "probe"
    generate_project(root, domain="probe", role="beta")
    service = (root / "hellen_probe/beta/public/service.py").read_text(encoding="utf-8")
    assert "hellen_probe.psi.contracts.alpha" in service
    assert "hellen_probe.alpha" not in service.replace("hellen_probe.psi.contracts.alpha", "")


def test_hellen_is_ignored(tmp_path: Path) -> None:
    root = tmp_path / "probe"
    generate_project(root, domain="probe", role="beta")
    assert ".hellen/" in (root / ".gitignore").read_text(encoding="utf-8")


def test_package_init_is_filled_and_exports_version(tmp_path: Path) -> None:
    """Шаблон не оставляет `{dist}`/`{domain}`, а пакет отдаёт версию."""
    root = tmp_path / "probe"
    generate_project(root, domain="probe", role="beta")
    text = (root / "hellen_probe/__init__.py").read_text(encoding="utf-8")
    assert "{dist}" not in text
    assert "{domain}" not in text
    assert "from hellen_probe.psi.contracts.mu import __version__ as __version__" in text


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
