# FlaUI for Python

> The complete FlaUI Windows UI Automation API — made Pythonic, typed, and batteries-included.

![FlaUI Logo](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/logo.png>)

[![PyPI version](<https://img.shields.io/pypi/v/flaui-uiautomation-wrapper?color=2dd4bf&label=PyPI>)](<https://pypi.org/project/flaui-uiautomation-wrapper/>) [![Python versions](<https://img.shields.io/badge/python-3.11 %7C 3.12 %7C 3.13 %7C 3.14 %7C 3.15-2dd4bf>)](<https://pypi.org/project/flaui-uiautomation-wrapper/>) [![License](<https://img.shields.io/pypi/l/flaui-uiautomation-wrapper?color=2dd4bf>)](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/blob/master/LICENSE>) [![GitHub stars](<https://img.shields.io/github/stars/amruthvvkp/flaui-uiautomation-wrapper?style=flat&color=2dd4bf>)](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper>)

Automate any Windows application — WinForms, WPF, Win32, or Store apps — from Python with a clean, fully typed API that maps **1:1** to the battle-tested [FlaUI](<https://github.com/FlaUI/FlaUI>) C\# library. No driver binaries to manage, no framework lock-in.

[Get started](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/basics/index.md>) [API Reference](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/index.md>) [Why FlaUI for Python?](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/motivation/index.md>)

## Installation

FlaUI for Python targets **Python 3.11–3.15** on **Windows** (the bundled FlaUI DLLs require the Windows UI Automation stack). All C\# dependencies ship inside the wheel — there are no external drivers to install.

```
pip install flaui-uiautomation-wrapper
```

```
uv add flaui-uiautomation-wrapper
```

> [!TIP]
>
> **Install not working?**
>
> Use **64-bit** CPython 3.11–3.15 with the **.NET Framework 4.8** runtime (built into Windows 10 1903+, Windows 11 and Windows Server 2022+). On Python 3.10 or older, pip quietly installs a legacy `0.x` release instead of failing. For that, missing runtimes, blocked DLLs, proxies and offline installs, see [Installation problems](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/troubleshooting/index.md#installation-problems>).

### Trying a beta

We publish `1.0.0bN` betas on the road to v1.0. Pre-releases are **not** installed by default — opt in explicitly:

```
pip install --pre --upgrade flaui-uiautomation-wrapper
# or pin an exact beta for reproducibility
pip install flaui-uiautomation-wrapper==1.0.0b1
```

```
uv pip install --prerelease=allow flaui-uiautomation-wrapper
```

See [Road to v1.0](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/release-plan/index.md>) for the beta-soak plan and how to give feedback.

## Get Started

> [!NOTE]
>
> **Why the C\# examples?**
>
> Upstream [FlaUI](<https://github.com/FlaUI/FlaUI>) has limited written documentation, so throughout these docs we pair each Python snippet with the **equivalent C\# code** for reference. If you have seen a pattern in the original C\# library, the side-by-side tabs make it easy to map it onto the Python API.

```
# Standard initialization
from flaui.lib.pythonnet_bridge import setup_pythonnet_bridge
setup_pythonnet_bridge()

from flaui.modules.automation import Automation
from flaui.lib.enums import UIAutomationTypes

with Automation(UIAutomationTypes.UIA3) as automation:
    automation.application.launch_store_app("Microsoft.WindowsCalculator_8wekyb3d8bbwe!App")
    window = automation.application.get_main_window(automation)
    window.find_first_descendant(automation.cf.by_automation_id("num7Button")).as_button().invoke()
```

```
using FlaUI.UIA3;
using FlaUI.Core;

using var automation = new UIA3Automation();
using var app = Application.LaunchStoreApp("Microsoft.WindowsCalculator_8wekyb3d8bbwe!App");
var window = app.GetMainWindow(automation);
window.FindFirstDescendant(cf => cf.ByAutomationId("num7Button")).AsButton().Invoke();
```

The full Calculator script, plus Notepad and the bundled test apps, is in the [Example Gallery](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/examples/gallery/index.md>). Every snippet there runs.

## Performance

|  | Measured median |
| --- | --- |
| Overhead over calling FlaUI C\# directly | None measurable (under the 5 ms gate on every operation) |
| Element lookup vs pywinauto's `uia` backend | 1.5–5.6× faster (35 ms vs 198 ms by name on WinForms) |
| Mouse click vs pywinauto | 4.5–5× faster (127 ms vs 566 ms on WinForms)¹ |

*Setup:* Windows 11, Python 3.11, the bundled WinForms and WPF test apps, wrapper on UIA3, 100 runs, default timings on both sides. ¹ pywinauto waits out the double-click time before every click. pywinauto's `win32` backend beats both libraries' UIA paths on finds and checkbox/radio actions where it applies (WinForms only, no AutomationId); its clicks take as long as `uia`'s. Full numbers: [Performance](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/performance/index.md#compared-with-pywinauto>).

## Why FlaUI for Python?

- **Native UI Automation**

  ---

  Built on Microsoft's UI Automation (UIA) so you can inspect and drive any Windows application — WinForms, WPF, Win32, and Store apps alike.
- **Modern & Typed**

  ---

  Every element, pattern, and coordinate is backed by **Pydantic** — giving you autocompletion, IDE intellisense, and validation before calls cross the interop boundary.
- **Batteries Included**

  ---

  Zero-configuration setup. All FlaUI DLLs are bundled in the wheel — no driver binaries or external runtimes to manage.
- **Dual-Backend Support**

  ---

  Switch seamlessly between **UIA3** (COM-based, for modern apps) and **UIA2** (managed, for legacy apps) with a single argument.
- **Advanced Element Search**

  ---

  Find elements by Accessibility ID, Name, XPath, or arbitrary `ConditionFactory` logic — plus a full set of UIA patterns (Toggle, Select, Expand, Scroll, …).
- **Resilient & Debuggable**

  ---

  Built-in `Retry`, dynamic timeouts, and input waiting keep tests stable; on-screen overlays, capture, and video recording make failures easy to diagnose.

## Works with any test framework

No lock-in to a single runner. Use FlaUI for Python with **pytest**, **unittest**, **Robot Framework**, **Behave**, **TestPlan**, or your own harness — see the [Examples](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/examples/pytest/index.md>).

## Bundled Library Versions

# FlaUI Binary Versions

| Library | Version | Framework | Dependency | License |
| --- | --- | --- | --- | --- |
| Core | 5.0 | .Net Framework 4.8 | System.CodeDom.dll | MIT |
| UIA3 | 5.0 | .Net Framework 4.8 | System.CodeDom.dll | MIT |
| UIA2 | 5.0 | .Net Framework 4.8 | Interop.UIAutomationClient.dll, System.CodeDom.dll | MIT |

## Inspirations & Credits

- **[FlaUI](<https://github.com/FlaUI/FlaUI>)**: The core logic and test applications are derived from the upstream C\# project.
- **[robotframework-flaui](<https://github.com/GDATASoftwareAG/robotframework-flaui>)** (GDATA): The prior-art Python integration for FlaUI that influenced this project's direction.
- **[Python.NET](<https://github.com/pythonnet/pythonnet>)**: The interop bridge that makes calling FlaUI from Python possible.
- **[Playwright](<https://playwright.dev/python/>) / [`pytest-playwright`](<https://github.com/microsoft/playwright-pytest>)** and **[FlaUIRecorder](<https://github.com/twenzel/FlaUIRecorder>)**: Inspirations for the planned recorder and pytest tooling.
- **Community**: Special thanks to the contributors of FlaUI and the Python.NET team.

## Next Steps

- **[Basics](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/basics/index.md>)**: Learn the core workflow: Initialize → Launch → Find → Interact.
- **[Advanced Concepts](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/advanced/index.md>)**: Master XPath, ConditionFactory, and Caching.
- **[API Reference](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/index.md>)**: Explore the full method documentation for every control.
- **[Troubleshooting](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/troubleshooting/index.md>)**: Resolve common setup and finding issues.
- **[Road to v1.0](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/release-plan/index.md>)**: See how the project gets to a stable `v1.0.0`, how to test betas, and how docs are versioned.
