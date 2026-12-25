"""Checks the version that the beta workflow picks."""

import importlib.util
from pathlib import Path
from types import ModuleType

import pytest

SCRIPT = Path(__file__).parents[2] / "scripts" / "next_beta.py"


@pytest.fixture(name="script", scope="module")
def load_script() -> ModuleType:
    """Import ``scripts/next_beta.py``."""
    spec = importlib.util.spec_from_file_location("next_beta", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize(
    ("project", "released", "expected"),
    [
        ("1.0.0", ["0.1.1"], "1.0.0b1"),
        ("1.0.0", ["0.1.1", "1.0.0b9", "1.0.0b29"], "1.0.0b30"),
        ("1.0.0", ["1.0.0b30", "1.0.0"], "1.0.1b1"),
        ("1.0.0", ["1.0.0", "1.0.1b1", "1.0.1b2"], "1.0.1b3"),
        ("1.0.0", ["1.0.9", "1.0.10"], "1.0.11b1"),
        ("1.1.0", ["1.0.0", "1.0.1b2"], "1.1.0b1"),
        ("1.0.0", ["1.0.0", "2.0.0"], "2.0.1b1"),
        ("1.0.0", [], "1.0.0b1"),
    ],
)
def test_next_beta(script: ModuleType, project: str, released: list[str], expected: str) -> None:
    """A beta is newer than every stable release and never reuses a number."""
    assert script.next_beta(script.next_series(project, released), released) == expected
