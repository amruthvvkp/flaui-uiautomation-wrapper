"""Checks that the parity page explains every C# type that has no complete Python class."""

import importlib
import importlib.util
from pathlib import Path
import re
from types import ModuleType
from typing import Any

from flaui.core.automation_base import AutomationBase
from flaui.core.automation_elements import AutomationElement
from flaui.core.patterns.patterns import Patterns
import pytest

SCRIPT = Path(__file__).parents[2] / "scripts" / "parity_audit.py"


@pytest.fixture(name="audit", scope="module")
def load_audit() -> ModuleType:
    """Import ``scripts/parity_audit.py``."""
    spec = importlib.util.spec_from_file_location("parity_audit", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    import sys

    sys.modules[spec.name] = module  # dataclasses look the module up by name
    spec.loader.exec_module(module)
    return module


def _resolve(path: str) -> Any:
    """Import the longest module prefix of a dotted path and read the rest as attributes."""
    parts = path.split(".")
    for size in range(len(parts), 0, -1):
        try:
            found: Any = importlib.import_module(".".join(parts[:size]))
        except ModuleNotFoundError:
            continue
        for name in parts[size:]:
            found = getattr(found, name)
        return found
    raise AssertionError(f"{path} does not exist")


def _check(code: str, libraries: dict[str, set[str]]) -> None:
    """Fail when a reference in the "Use in Python" column does not exist."""
    head, _, rest = code.partition(".")
    if head == "flaui":
        _resolve(code)
    elif code.startswith("element.patterns."):
        assert hasattr(Patterns, rest.split(".")[1]), code
    elif head == "element":
        assert rest == "raw_element" or hasattr(AutomationElement, rest), code
    elif head == "automation_base":
        name, _, member = rest.partition(".")
        assert hasattr(AutomationBase, name), code
        assert not member or member in libraries[name], code


def test_every_gap_is_explained_with_a_real_alternative(audit: ModuleType) -> None:
    """Each type that is not covered has a reason, and an alternative that exists."""
    types = audit.collect_csharp_types()
    classes = audit.collect_python_classes()
    members = {cs.name: cs.members for cs in types}
    libraries = {"property_library": members["IPropertyLibrary"], "event_library": members["IEventLibrary"]}
    unexplained, checked = [], 0
    for cs in types:
        if audit.classify(cs, classes)[0] == "covered":
            continue
        found = audit.alternative_for(cs)
        if found is None or not found.why or not found.use:
            unexplained.append(f"{cs.assembly}: {cs.name}")
            continue
        for code in re.findall(r"`([\w.]+)`", found.use):
            _check(code, libraries)
            checked += 1
    assert not unexplained
    assert checked > 100
