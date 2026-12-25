"""Tests for ``scripts/ci_level.py``, which decides how much CI runs on a pull request."""

from __future__ import annotations

import importlib.util
from pathlib import Path
from types import ModuleType

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(scope="module")
def ci_level() -> ModuleType:
    """Load the script as a module."""
    spec = importlib.util.spec_from_file_location("ci_level", REPO_ROOT / "scripts" / "ci_level.py")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize(
    ("paths", "expected"),
    [
        (["README.md", "docs/index.md", "examples/README.md"], "docs"),
        (["plugins/flaui/skills/flaui-setup/SKILL.md", ".github/workflows/docs.yml"], "docs"),
        (["docs/index.md", "tests/unit/core/test_wait.py"], "unit"),
        (["docs/index.md", "flaui/core/input.py"], "full"),
        (["flaui/bin/Version.md"], "full"),
        (["tests/conftest.py"], "full"),
        (["tests/ui/core/test_window.py"], "full"),
        (["test_applications/WPFApplication/app.exe"], "full"),
        (["uv.lock"], "full"),
        (["pyproject.toml"], "full"),
        (["azure-pipelines.yml"], "full"),
        ([".appveyor.yml"], "full"),
        (["scripts/ci_level.py"], "full"),
        (["scripts/wheel_smoke.py"], "full"),
        (["scripts/build_llms_txt.py"], "docs"),
        (["docs", "something_new.txt"], "full"),
        ([], "full"),
    ],
)
def test_level_for_changes(ci_level: ModuleType, paths: list[str], expected: str) -> None:
    """The file that needs the most testing decides, and unknown files get the full run."""
    assert ci_level.level_for_changes(paths) == expected


def test_descriptive_pyproject_changes(ci_level: ModuleType) -> None:
    """Links and descriptions in pyproject.toml need no UI run; dependencies do."""
    before = '[project]\nname = "x"\ndependencies = ["a"]\n[project.urls]\nHomepage = "https://old"\n'
    assert ci_level.only_descriptive_changes(before, before.replace("old", "new"))
    assert not ci_level.only_descriptive_changes(before, before.replace('"a"', '"b"'))
    assert ci_level.level_for_changes(["pyproject.toml"], pyproject_descriptive=True) == "docs"
    assert ci_level.level_for_changes(["pyproject.toml", "uv.lock"], pyproject_descriptive=True) == "full"
