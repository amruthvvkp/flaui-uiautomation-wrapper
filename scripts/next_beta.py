"""Print the version of the next beta, for ``release-beta.yml`` and ``publish-testpypi.yml``.

The series is the version in ``pyproject.toml`` until that version, or a newer one, is released. After
that it is the next patch release, so a beta is always newer than the latest stable release:
``1.0.0b30``, then ``1.0.0``, then ``1.0.1b1``. Set a higher version in ``pyproject.toml`` (for example
``1.1.0``) to start that series instead.

Usage::

    python scripts/next_beta.py            # 1.0.1b1
    python scripts/next_beta.py --series   # 1.0.1
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess
import tomllib
from typing import Iterable
import urllib.request

REPO_ROOT = Path(__file__).resolve().parent.parent
PYPI_URL = "https://pypi.org/pypi/flaui-uiautomation-wrapper/json"


def next_series(project_version: str, released: Iterable[str]) -> str:
    """Return the ``X.Y.Z`` that the next beta leads up to.

    :param project_version: The version in ``pyproject.toml``.
    :param released: Known versions, stable and pre-release.
    :return: ``project_version``, or the patch after the latest stable release when that is newer.
    """
    series = tuple(int(part) for part in project_version.split("."))
    stable = [tuple(int(part) for part in v.split(".")) for v in released if re.fullmatch(r"\d+\.\d+\.\d+", v)]
    if stable:
        major, minor, patch = max(stable)
        series = max(series, (major, minor, patch + 1))
    return ".".join(str(part) for part in series)


def next_beta(series: str, released: Iterable[str]) -> str:
    """Return the first unused beta version of ``series``.

    :param series: The ``X.Y.Z`` the beta leads up to.
    :param released: Known versions, stable and pre-release.
    :return: ``series`` with the next ``bN`` suffix.
    """
    matches = (re.fullmatch(re.escape(series) + r"b(\d+)", version) for version in released)
    return f"{series}b{max((int(match.group(1)) for match in matches if match), default=0) + 1}"


def known_versions() -> set[str]:
    """Return every version that has a git tag or is on PyPI.

    Both are needed: an upload that is still running (or failed) is not on PyPI yet, and its number must
    not be reused.

    :return: Versions without a leading ``v``.
    """
    tags = subprocess.run(
        ["git", "ls-remote", "--tags", "--refs", "origin"], cwd=REPO_ROOT, check=True, capture_output=True, text=True
    ).stdout
    versions = {line.rpartition("refs/tags/")[2].removeprefix("v") for line in tags.splitlines()}
    try:
        with urllib.request.urlopen(PYPI_URL, timeout=15) as response:
            versions.update(json.load(response)["releases"])
    except (OSError, ValueError, KeyError):  # PyPI is unreachable: the tags are enough.
        pass
    return versions


def main() -> None:
    """Print the next beta version, or only its series."""
    parser = argparse.ArgumentParser(description="Print the version of the next beta.")
    parser.add_argument("--series", action="store_true", help="print only the X.Y.Z part")
    args = parser.parse_args()
    project = tomllib.loads((REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    released = known_versions()
    series = next_series(project["version"], released)
    print(series if args.series else next_beta(series, released))


if __name__ == "__main__":
    main()
