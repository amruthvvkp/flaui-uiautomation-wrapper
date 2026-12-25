"""Print how much of the test suite a pull request needs: ``docs``, ``unit`` or ``full``.

The last line of the output is the level; the lines before it give the level of each changed file.

Both CI systems call this on pull requests (``azure-pipelines.yml`` and ``.appveyor.yml``). The level
comes from the files that differ between the merge commit CI checks out and the target branch:

- ``docs``: documentation, examples, agent skills, repository scripts and GitHub workflows.
- ``unit``: the above plus ``tests/unit``.
- ``full``: everything else, including any file this script does not know.

When the changes cannot be determined the answer is ``full``, so a mistake costs time, not coverage.

Usage::

    python scripts/ci_level.py                 # inside CI: compares HEAD with its first parent
    python scripts/ci_level.py --base master   # locally: compares HEAD with where it left master
"""

from __future__ import annotations

import argparse
from pathlib import Path
import subprocess
import tomllib
from typing import Iterable

REPO_ROOT = Path(__file__).resolve().parent.parent
LEVELS = ("docs", "unit", "full")

# Checked in order; the first match decides. A pattern ending in "/" matches everything below it.
RULES: tuple[tuple[str, str], ...] = (
    ("scripts/ci_level.py", "full"),
    ("scripts/wheel_smoke.py", "full"),
    ("tests/unit/", "unit"),
    ("tests/README.md", "docs"),
    ("docs/", "docs"),
    ("examples/", "docs"),
    ("plugins/", "docs"),
    ("overrides/", "docs"),
    ("mkdocstrings_templates/", "docs"),
    ("badges/", "docs"),
    ("scripts/", "docs"),
    (".agents/", "docs"),
    (".claude-plugin/", "docs"),
    (".github/", "docs"),
    (".vscode/", "docs"),
    ("zensical.toml", "docs"),
    ("_config.yml", "docs"),
    ("logo.png", "docs"),
    (".gitignore", "docs"),
    ("AGENTS.md", "docs"),
    ("CLAUDE.md", "docs"),
    ("CODE_OF_CONDUCT.md", "docs"),
    ("README.md", "docs"),
    ("ROADMAP.md", "docs"),
    ("SECURITY.md", "docs"),
)

# [project] keys that only describe the package on PyPI and cannot change how it installs or runs.
DESCRIPTIVE_KEYS = ("authors", "classifiers", "description", "keywords", "maintainers", "urls")


def level_for_path(path: str) -> str:
    """Return the level one changed file needs.

    :param path: Path relative to the repository root, with forward slashes.
    :return: One of :data:`LEVELS`; ``full`` for a path no rule covers.
    """
    for pattern, level in RULES:
        if path == pattern or (pattern.endswith("/") and path.startswith(pattern)):
            return level
    return "full"


def only_descriptive_changes(before: str, after: str) -> bool:
    """Return whether two versions of ``pyproject.toml`` differ only in descriptive metadata.

    :param before: The old file content.
    :param after: The new file content.
    :return: True when everything except :data:`DESCRIPTIVE_KEYS` is equal.
    """
    parsed = [tomllib.loads(before), tomllib.loads(after)]
    for data in parsed:
        for key in DESCRIPTIVE_KEYS:
            data.get("project", {}).pop(key, None)
    return parsed[0] == parsed[1]


def level_for_changes(paths: Iterable[str], pyproject_descriptive: bool = False) -> str:
    """Return the highest level that any changed file needs.

    :param paths: Changed paths; an empty list means the changes are unknown.
    :param pyproject_descriptive: Whether ``pyproject.toml`` changed only in descriptive metadata.
    :return: One of :data:`LEVELS`.
    """
    levels = ["docs" if p == "pyproject.toml" and pyproject_descriptive else level_for_path(p) for p in paths]
    return max(levels, key=LEVELS.index, default="full")


def _git(*args: str) -> str:
    """Run git in the repository and return its output."""
    command = ["git", "-c", "core.quotepath=off", *args]
    return subprocess.run(command, cwd=REPO_ROOT, check=True, capture_output=True, encoding="utf-8").stdout


def main() -> None:
    """Print the level of each changed file, then the overall level on the last line."""
    parser = argparse.ArgumentParser(description="Print the CI level for the current changes.")
    parser.add_argument("--base", help="Branch to compare with; CI merge commits do not need it.")
    base = parser.parse_args().base
    try:
        if base:
            before = _git("merge-base", base, "HEAD").strip()
        else:
            # A pull request build checks out a merge commit whose first parent is the target branch.
            before = _git("rev-parse", "--verify", "HEAD^1").strip()
            _git("rev-parse", "--verify", "HEAD^2")
        # --no-renames lists both names of a moved file, so moving a file out of flaui/ still counts.
        paths = _git("diff", "--name-only", "--no-renames", before, "HEAD").splitlines()
        descriptive = "pyproject.toml" in paths and only_descriptive_changes(
            _git("show", f"{before}:pyproject.toml"), _git("show", "HEAD:pyproject.toml")
        )
        level = level_for_changes(paths, descriptive)
        for path in paths:
            print(f"{level_for_changes([path], descriptive):5}{path}")
    except (subprocess.CalledProcessError, tomllib.TOMLDecodeError) as error:
        print(f"Cannot determine the changes, so everything runs: {error}")
        level = "full"
    print(level)


if __name__ == "__main__":
    main()
