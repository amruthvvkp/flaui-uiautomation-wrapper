# Agent Instructions for FlaUI Python Wrapper

## Primary Reference Document

**All development, testing, and contribution guidelines are consolidated in [CLAUDE.md](CLAUDE.md).**

CLAUDE.md is the **single source of truth** for durable project reference and contains:

- Complete architecture overview
- PythonNet bridge initialization patterns
- C# to Python mapping conventions
- Pydantic validation patterns
- Python compatibility and library preferences
- Coding standards and key files reference
- Documentation standards

Step-by-step / procedural guides live in `docs/` and are linked from CLAUDE.md's
"Where to find the tutorials" section:

- Pytest matrix configuration & writing matrix tests — [docs/contributing/testing.md](docs/contributing/testing.md)
- Test porting methodology from FlaUI C# — [docs/contributing/porting-tests.md](docs/contributing/porting-tests.md)
- Development workflow (UV), code quality, CI/CD (hybrid Azure Pipelines + AppVeyor) — [docs/contributing/development.md](docs/contributing/development.md)
- Bug tracking with pytest-bug — [docs/bug-tracking.md](docs/bug-tracking.md)
- Troubleshooting and known skips/xfails — [docs/troubleshooting.md](docs/troubleshooting.md)

## Agent Guidelines

When working on this project:

1. **Always read [CLAUDE.md](CLAUDE.md) first** to understand the project structure and conventions
2. **Follow the PythonNet bridge pattern** - `setup_pythonnet_bridge()` must be called before any C# imports
3. **Use fixture-based parametrization** for pytest matrix testing (not `@pytest.parametrize`)
4. **Apply `@handle_csharp_exceptions`** decorator to all C# interop methods (exempt: the `flaui/lib/system/drawing.py` value-type wrappers, and the bootstrap helpers `enable_csharp_logging`, `disable_csharp_logging`, `setup_pythonnet_bridge`)
5. **Maintain 1:1 mapping** with FlaUI C# API structure
6. **Use Pydantic models** for all element classes
7. **Write comprehensive docstrings** (95% coverage required)
8. **Add type hints** to all functions and test fixtures

## Agent Specializations

### Plan Agent
**Purpose**: Researches and outlines multi-step plans

**When to use**:
- Complex feature additions requiring architectural changes
- Test suite expansion across multiple elements
- Refactoring tasks affecting multiple modules

**What to provide**:
- Clear outline of the goal or problem
- Reference to relevant sections in CLAUDE.md
- Expected outcomes and success criteria

### Default Agent
**Purpose**: Implementation and code development

**Responsibilities**:
- Read CLAUDE.md before starting any task
- Follow all coding standards and conventions
- Implement C# to Python mappings
- Write tests with proper matrix configuration
- Update documentation when patterns change

## Common Tasks

### Adding a New Automation Element

1. Locate C# class in `FlaUI/src/FlaUI.Core/AutomationElements/`
2. Review "C# to Python Mapping Patterns" section in CLAUDE.md
3. Create Python class with appropriate mixins
4. Add all properties and methods with decorators
5. Add `as_*` conversion method to AutomationElement
6. Create tests following the matrix pattern (see [docs/contributing/testing.md](docs/contributing/testing.md))
7. Update element maps in `test_utilities/elements/`

### Porting C# Tests

1. Reference [docs/contributing/porting-tests.md](docs/contributing/porting-tests.md)
2. Locate original test in `FlaUI/src/FlaUI.Core.UITests/`
3. Create test class with proper fixtures
4. Port test methods maintaining logic parity
5. Add matrix skip logic if needed (see [docs/contributing/testing.md](docs/contributing/testing.md))
6. Run all 4 parametrizations to verify

### Updating the Agent Skills

The user-facing agent skills live in `plugins/flaui/skills/` and ship as a Claude Code and Codex plugin
(see [docs/ai-agents.md](docs/ai-agents.md)).

1. Copy Python snippets verbatim from a runnable file under `examples/`; never write new code in a skill
2. Name only real `flaui.*` paths; `tests/unit/test_agent_plugin.py` checks snippets, names and manifests
3. Keep the `version` in both `plugins/flaui/.claude-plugin/plugin.json` and `.codex-plugin/plugin.json` equal to `pyproject.toml`
4. Validate with `claude plugin validate . --strict` and `claude plugin validate ./plugins/flaui --strict`

### Debugging PythonNet Issues

1. Verify `setup_pythonnet_bridge()` is called first
2. Check "PythonNet Bridge" section in CLAUDE.md
3. Use late imports for circular dependencies
4. Review exception translation in `flaui/lib/exceptions.py`

## Important Reminders

- ⚠️ **Never** import C# types before calling `setup_pythonnet_bridge()`
- ⚠️ **Always** use `uv run` prefix for commands (not direct `pytest`)
- ⚠️ **Always** add type hints to test fixtures
- ⚠️ **Always** use fixture parametrization for matrix, not `@pytest.parametrize`
- ⚠️ **Always** convert C# exceptions with `@handle_csharp_exceptions`
- ⚠️ **CI is hybrid**: Azure Pipelines (`azure-pipelines.yml`, check `flaui-uiautomation-wrapper-ci`)
  gates linting/docs/smoke/packaging; AppVeyor (`.appveyor.yml`) is the Windows UI gate. AppVeyor is
  **trimmed**: the full UI suite runs only on `master` and on pull requests that change code it covers
  (`scripts/ci_level.py` decides from the changed files), on Python 3.11, 3.12 and 3.15; everything
  else runs the fast `tests/unit` subset. A PR with merge conflicts fails AppVeyor as
  "non-mergeable" — rebase/merge the base to clear it.
- ⚠️ **Docs are published only by GitHub Actions** (`.github/workflows/docs.yml`, mike → `gh-pages`:
  `dev`/`latest` from `master`, `MAJOR.MINOR`/`stable` on a stable release). There is no Azure
  `deploy_docs` stage. Pages Source must be "Deploy from a branch" → `gh-pages` / root.
- ⚠️ **No AI attribution on commits/PRs**: never add `Co-Authored-By: Claude …` (or any AI co-author)
  trailers, nor "🤖 Generated with …" footers, to commit messages or pull-request descriptions.
  See [CLAUDE.md → Git & Commit Conventions](CLAUDE.md#git--commit-conventions).

## Quick Links

- [CLAUDE.md - Complete Development Guide](CLAUDE.md)
- [Project README](README.md)
- [Contributing Guidelines](docs/contributing.md)
- [Copilot Instructions](.github/copilot-instructions.md)

---

**Remember**: When in doubt, refer to [CLAUDE.md](CLAUDE.md). It contains all the patterns, examples, and guidelines you need.
