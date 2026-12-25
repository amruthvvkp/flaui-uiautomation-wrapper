# FlaUI for Python

> Pythonic, type-safe Windows UI automation — the full FlaUI API in Python.

[![PyPI - Version](https://img.shields.io/pypi/v/flaui-uiautomation-wrapper)](https://pypi.org/project/flaui-uiautomation-wrapper/)
[![PyPI - Python Version](https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13%20%7C%203.14%20%7C%203.15-blue)](https://pypi.org/project/flaui-uiautomation-wrapper/)
[![PyPI - Downloads](https://img.shields.io/pypi/dm/flaui-uiautomation-wrapper)](https://pypi.org/project/flaui-uiautomation-wrapper/)
[![License](https://img.shields.io/github/license/amruthvvkp/flaui-uiautomation-wrapper)](https://github.com/amruthvvkp/flaui-uiautomation-wrapper/blob/master/LICENSE)

[![Build Status](https://dev.azure.com/amruthvvkp/amruthvvkp/_apis/build/status%2Fflaui-uiautomation-wrapper-ci?branchName=master)](https://dev.azure.com/amruthvvkp/amruthvvkp/_build/latest?definitionId=1&branchName=master)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
![Interrogate](https://raw.githubusercontent.com/amruthvvkp/flaui-uiautomation-wrapper/master/badges/interrogate_badge.svg)
[![Docs](https://img.shields.io/badge/docs-zensical-blue)](https://pyflaui.dev)

[FlaUI](https://github.com/FlaUI/FlaUI) is a .NET library for UI automated testing of Windows
desktop applications — Win32, WinForms, WPF, and Store apps — built on top of Microsoft's UI
Automation technology. **FlaUI for Python** brings the complete FlaUI API to Python via
[Python.NET](https://github.com/pythonnet/pythonnet), so you get the full power of FlaUI without
leaving the Python ecosystem.

Unlike existing Python integrations that are tied to a single test runner, FlaUI for Python is
plug-and-play and works with **any** Python framework — [pytest](https://docs.pytest.org/),
[Behave](https://behave.readthedocs.io/), [TestPlan](https://github.com/morganstanley/testplan),
`unittest`, or your own tooling — with first-class IDE intellisense backed by Pydantic models.

## Key Differentiators

- **Complete feature parity** — a 1:1 mapping of FlaUI's exposed C# API, not a thin subset.
- **Type safety** — every input/output is backed by Pydantic models for validation and IDE
  autocompletion.
- **Any test framework** — pytest, unittest, Behave, TestPlan, or none at all.
- **Pythonic API** — snake_case methods and Python-native types while preserving the C# structure.

## Installation

Windows-only · Python 3.11–3.15. FlaUI for Python is published on PyPI as
`flaui-uiautomation-wrapper`. The required C# DLLs are bundled in the wheel, so there are no
separate driver binaries to manage.

```bash
pip install flaui-uiautomation-wrapper
```

```bash
uv add flaui-uiautomation-wrapper
```

Requires 64-bit CPython 3.11–3.15 and the .NET Framework 4.8 runtime (built into current Windows).
If the install or the first `setup_pythonnet_bridge()` call fails, see
[Installation problems](https://github.com/amruthvvkp/flaui-uiautomation-wrapper/blob/master/docs/troubleshooting.md#installation-problems).

## Quick start

```python
from flaui.lib.pythonnet_bridge import setup_pythonnet_bridge

# MUST run before importing any C#-backed modules
setup_pythonnet_bridge()

from flaui.lib.enums import UIAutomationTypes
from flaui.modules.automation import Automation

automation = Automation(UIAutomationTypes.UIA3)
main_window = automation.application.launch("notepad.exe").get_main_window(automation)
main_window.find_first_by_x_path("//Button[@Name='OK']").as_button().invoke()
```

## Performance

| | Measured median |
|-|-----------------|
| Overhead over calling FlaUI C# directly | None measurable (under the 5 ms gate on every operation) |
| Element lookup vs pywinauto's `uia` backend | 1.5–5.6× faster (35 ms vs 198 ms by name on WinForms) |
| Mouse click vs pywinauto | 4.5–5× faster (127 ms vs 566 ms on WinForms)¹ |

*Setup:* Windows 11, Python 3.11, the bundled WinForms and WPF test apps, wrapper on UIA3, 100 runs,
default timings on both sides. ¹ pywinauto waits out the double-click time before every click.
pywinauto's `win32` backend beats both libraries' UIA paths on finds and checkbox/radio actions
where it applies (WinForms only, no AutomationId); its clicks take as long as `uia`'s. Full numbers: [Performance](https://github.com/amruthvvkp/flaui-uiautomation-wrapper/blob/master/docs/performance.md#compared-with-pywinauto).

## Documentation

Full documentation lives at
**[pyflaui.dev](https://pyflaui.dev)**,
including:

- **Basics & Advanced** guides (Initialize → Launch → Find → Interact, XPath, ConditionFactory,
  caching) with side-by-side Python/C# examples.
- **API Reference** auto-generated for every control and pattern.
- **Examples** for pytest, unittest, Behave, TestPlan, and Robot Framework.
- **Contributing** guides for development, testing, and porting C# tests.

### Use with AI agents

FlaUI ships agent skills as a plugin for Claude Code and OpenAI Codex, plus
[`llms.txt`](https://pyflaui.dev/llms.txt) and
[`llms-full.txt`](https://pyflaui.dev/llms-full.txt) for any LLM
tool. In Claude Code:

```text
/plugin marketplace add amruthvvkp/flaui-uiautomation-wrapper
/plugin install flaui@flaui-uiautomation-wrapper
```

For Codex, run `codex plugin marketplace add amruthvvkp/flaui-uiautomation-wrapper`, then
`codex plugin add flaui@flaui-uiautomation-wrapper`. The details are in
[Use with AI agents](https://pyflaui.dev/latest/ai-agents/).

## Roadmap

The [`ROADMAP.md`](https://github.com/amruthvvkp/flaui-uiautomation-wrapper/blob/master/ROADMAP.md) lists what is done and what
comes after 1.0, including companion tooling: an MCP server, a `pytest-flaui` plugin and a
record-and-generate recorder.

Have an idea or feature request? Join the
[GitHub Discussions](https://github.com/amruthvvkp/flaui-uiautomation-wrapper/discussions).

## Inspirations & Credits

- **[FlaUI](https://github.com/FlaUI/FlaUI)** — the C# library this project wraps; its core logic and
  test applications are the foundation of FlaUI for Python.
- **[robotframework-flaui](https://github.com/GDATASoftwareAG/robotframework-flaui)** (GDATA) — the
  prior-art Python integration for FlaUI that influenced this project's direction.
- **[Python.NET](https://github.com/pythonnet/pythonnet)** — the interop bridge that makes calling
  FlaUI from Python possible.
- **[Playwright](https://playwright.dev/python/)** / **[`pytest-playwright`](https://github.com/microsoft/playwright-pytest)**
  and **[FlaUIRecorder](https://github.com/twenzel/FlaUIRecorder)** — inspirations for the planned
  recorder and pytest tooling.

## Contributing

Contributions are welcome! See [docs/contributing.md](https://github.com/amruthvvkp/flaui-uiautomation-wrapper/blob/master/docs/contributing.md) for the development
workflow, coding standards, and testing guidelines.

## Security

Please report vulnerabilities **privately** through
[GitHub Security Advisories](https://github.com/amruthvvkp/flaui-uiautomation-wrapper/security/advisories/new),
not as public issues. See [SECURITY.md](https://github.com/amruthvvkp/flaui-uiautomation-wrapper/blob/master/SECURITY.md) for supported versions, scope, and response
targets.

## License

Licensed under the [MIT License](https://github.com/amruthvvkp/flaui-uiautomation-wrapper/blob/master/LICENSE). The package bundles FlaUI and other MIT-licensed DLLs;
their notices are in [THIRD-PARTY-NOTICES.txt](https://github.com/amruthvvkp/flaui-uiautomation-wrapper/blob/master/THIRD-PARTY-NOTICES.txt). Earlier releases (0.1.x and the first 1.0.0 betas) were
published under LGPL-3.0-or-later.
