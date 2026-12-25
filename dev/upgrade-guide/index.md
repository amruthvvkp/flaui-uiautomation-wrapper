# Upgrade guide

This guide covers the ways people arrive at **FlaUI for Python 1.x**:

- **[Upgrading from 0.x](<#upgrading-from-0x>)**: you used the old 0.x release on PyPI, published several years ago.
- **[Changes since the 1.0 betas](<#changes-since-the-10-betas>)**: renamed APIs, old to new.
- **[Migrating from FlaUI C\#](<#migrating-from-flaui-c>)**: you have FlaUI tests or tools in C\# and want to move them, or write new ones, in Python.

Have a whole suite to move? [Let an AI agent do it](<#upgrade-a-test-suite-with-an-ai-agent>) with a ready-made prompt.

## Upgrade a test suite with an AI agent

Claude Code, OpenAI Codex and similar coding agents can upgrade a whole suite for you. Open the agent in your test repository and paste this prompt. It covers both 0.x and the 1.0 betas, and has the agent show you its plan before it changes anything.

Prompt for Claude Code, Codex or another coding agent

```
Upgrade this repository's UI automation from an older flaui-uiautomation-wrapper to 1.x.

Read these first. They are the only source for API names; do not guess names or port them from C#:
- https://amruthvvkp.github.io/flaui-uiautomation-wrapper/latest/upgrade-guide/index.md (old to new names)
- https://amruthvvkp.github.io/flaui-uiautomation-wrapper/latest/llms.txt (index of the docs; fetch the pages you need)
If the FlaUI skills are installed, use them too.

Step 1: inspect, change nothing.
- Work out the old version from the requirements or lock files and the imports.
  `flaui.wrappers` or `UIAutomation(...)` means 0.x: use "Upgrading from 0.x".
  `flaui.modules.automation` means a 1.0 beta: use "Changes since the 1.0 betas".
- List every file that uses flaui, the test framework, how the app is launched, and how the tests are run.
- Check that Python is 3.11 to 3.15, 64-bit. If not, stop and tell me.
- Show me the list and your plan, then wait for my OK.

Step 2: upgrade.
- Work on a new git branch. Do not commit or push unless I ask.
- Change the requirement to flaui-uiautomation-wrapper>=1.0,<2 (>=1.0.0b29,<2 if 1.0 is not on PyPI yet).
  Install it in a virtual environment.
- Call setup_pythonnet_bridge() once, before any other flaui import. With pytest, put it at the top of conftest.py
  and stop import sorters from moving it.
- Fix shared code first (fixtures, base classes, page objects), then the tests, a few files at a time.
- Read each call before changing it. Names such as .value, .select and .application also exist outside flaui, so do
  not use blind search and replace.

Step 3: keep the tests honest.
- Keep each test's purpose and assertions. Do not delete, skip, loosen or add retries to a test to make it pass.
- 0.x read properties once, when the element was found. 1.x reads them live. If a test compares before and after,
  save the "before" value in a variable first. If an assertion only holds because 0.x values went stale, leave it
  and ask me what the test should check.
- A missing element raises ElementNotFound in 1.x. Replace checks for None with that exception.
- Compare states with enums such as ToggleState.On, not with strings or numbers.

Step 4: check.
- After each group of files, run the tests that do not touch the screen, and at least import and collect the rest
  (pytest --collect-only).
- UI tests take over the mouse and keyboard. Ask me before running them, and run them one at a time, not in parallel.
- When a test fails, find the cause before editing. If it looks like a real bug in the application, report it and
  leave the test as it is.
- "Windows fatal exception" stack traces from a passing test are noise from pytest's faulthandler. Run pytest with
  -p no:faulthandler.
- Search again for leftover old names: flaui.wrappers, UIAutomation(, FlaUI. imports, cast_type_converter,
  AutomationElementExtensions, get_toogle_state, get_is_checked, get_is_toggled, .element, ByAutomationId and other
  PascalCase calls.

Finish with a short report: files changed, tests passed, failed and not run, anything whose behaviour changed, and
anything you were unsure about.
```

For better results, install the [FlaUI agent skills](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/ai-agents/index.md>) first. They teach the agent how to find elements and write tests with 1.x. If the agent cannot open web pages, download [`llms-full.txt`](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/llms-full.txt>) into the repository and tell it to read that file instead.

> [!WARNING]
>
> **Review the result like any other change**
>
> Commit your work before you start, so the diff shows only the upgrade. Check that no assertion was weakened, then run the full suite on a machine where nobody is using the mouse.

## Upgrading from 0.x

> [!WARNING]
>
> **0.x → 1.x is not a drop-in upgrade**
>
> The old 0.x package was a thin, experimental wrapper. The 1.x line is effectively a ground-up rewrite with a different, fully typed API surface. Treat this as **re-onboarding**, not a version bump. Read [Basics](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/basics/index.md>) once after upgrading — it is short and covers the new canonical workflow end to end.

### What changed at a glance

| Area | 0.x (old) | 1.x (new) |
| --- | --- | --- |
| Python support | 3.8-era | **3.11–3.15** |
| API surface | thin, partial | **1:1 FlaUI parity** (elements, patterns, events, capturing) |
| Types | minimal | **Pydantic models** end to end, IDE autocomplete |
| Methods | mixed | **snake\_case**, mirroring the C\# API |
| Returns | raw values | Python **enums**, wrapped types (`Rectangle`, `Point`, …) |
| Errors | raw .NET exceptions | translated **Python exception hierarchy** |
| UIA2/UIA3 | ad hoc | explicit `AutomationBase` facades |
| License | LGPL-3.0-or-later | **MIT** (the first 1.0.0 betas were LGPL) |

### Before you upgrade

1. **Check your Python version.** 1.x requires Python **3.11+**. Upgrade your interpreter first if you are on 3.10 or older.
2. **Pin your old version** while you migrate, so existing scripts keep working:

   ```
   pip install "flaui-uiautomation-wrapper<1"
   ```
3. Migrate in a branch/virtualenv, then switch over.

### Installing 1.x

```
pip install --upgrade flaui-uiautomation-wrapper
```

```
pip install --pre --upgrade flaui-uiautomation-wrapper
```

Betas carry changes that are not in a stable release yet — see [Testing a beta release](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/release-plan/index.md#testing-a-beta-release>).

### The new canonical workflow

Initialize the PythonNet bridge **before** importing any C\#-backed modules, then drive everything through the high-level `Automation` entry point:

```
from flaui.lib.pythonnet_bridge import setup_pythonnet_bridge

setup_pythonnet_bridge()  # must run first

from flaui.modules.automation import Automation
from flaui.lib.enums import UIAutomationTypes

with Automation(UIAutomationTypes.UIA3) as automation:
    automation.application.launch("notepad.exe")
    main_window = automation.application.get_main_window(automation)
    main_window.find_first_by_x_path("//Button[@Name='OK']").as_button().invoke()
```

New in 1.x and worth adopting:

- **Context managers** — `with Automation(UIAutomationTypes.UIA3) as automation:` disposes the automation and closes the app automatically.
- **Typed results** — properties return enums (e.g. `ToggleState.On`) and wrapped geometry types, not bare strings/ints. Assert against enums, not strings.
- **Condition factory & XPath** — flexible search via `ConditionFactory` or `find_*_by_x_path`.

### 0.x names and their 1.x replacements

These are the names in 0.1.1, the last 0.x release. Element classes and most methods kept their names.

| 0.1.1 | 1.x |
| --- | --- |
| `flaui.wrappers.ui_automation.UIAutomation(...)` | `flaui.modules.automation.Automation(...)` |
| `UIAutomation.automation` (raw C\# object) | `Automation.automation_base`, or `Automation.cs_automation` for the raw C\# object |
| `flaui.wrappers.core.applicaiton.Application` | `flaui.core.application.Application`, or the ready-made `automation.application` |
| `app = app.launch(...)`, `app = app.attach(...)` | `automation.application.launch(...)`; it updates and returns the same object |
| `UIAutomation.automation.Dispose()` | `automation.automation_base.dispose()`, or use `with Automation(...)` |
| `UIAutomation.main_window` | Keep the result of `Application.get_main_window` yourself |
| `app.get_main_window()`, `app.application.GetMainWindow(...)`, `app.get_all_top_level_windows()` | Pass the automation: `app.get_main_window(automation)` |
| `wait_while_busy(time_out=...)`, `wait_while_main_handle_is_missing(time_out=...)` | `timeout=...` |
| `launch_store_app(app_user_model_ltd=...)` | `app_user_model_id=...` |
| `flaui.wrappers.core.automation_elements` | `flaui.core.automation_elements` |
| `AutomationElement(element)`, `Button(element)`, `element.element` | `AutomationElement(raw_element=...)`, `element.as_button()`, `element.raw_element` |
| `AutomationElementExtensions.as_check_box(element)` and the other `as_*` helpers | Methods on the element: `AutomationElement.as_check_box` |
| Raw C\# calls on `element.element`, such as `.Toggle()` or `.Patterns` | The snake\_case member on the element: `.toggle()`, `.patterns` |
| `from FlaUI.Core.Definitions import ToggleState` | `from flaui.core.definitions import ToggleState` |
| `cf.ByAutomationId(...)`, `cf.ByName(...)` on the raw C\# factory | `cf.by_automation_id(...)`, `cf.by_name(...)` |
| `CheckBox.get_toogle_state()` | `CheckBox.toggle_state`, a `ToggleState` |
| `CheckBox.get_is_checked()` | `CheckBox.is_checked` |
| `CheckBox.get_is_toggled()`, `CheckBox.is_toggled` | `CheckBox.is_toggled()`, now a method |
| `CheckBox.set_toogle_state()`, `set_is_checked()`, `set_is_toggled()` | `CheckBox.toggle()`, or assign to `CheckBox.toggle_state` |
| `Slider.get_large_increase_button()`, `get_large_decrease_button()` | `Slider.large_increase_button()`, `Slider.large_decrease_button()` |
| `Spinner.get_increase_button()`, `get_decrease_button()` | `Spinner.increase_button()`, `Spinner.decrease_button()` |
| `MenuItems(menu.items).this("File")` | `Menu.get_item_by_name("File")` |
| `is_property_supported_direct(property=...)` | `property_id=...` |
| `Calendar.select_date(date=...)`, `add_to_selection(date=...)` | `value=...` |
| `flaui.lib.cast_type_converter.TypeConverter.cast_to_py_list`, `cast_to_py_dict` | `flaui.lib.collections.TypeCast.py_list`, `flaui.lib.collections.TypeCast.py_dict` |

Two behaviours also changed:

- **Properties are live.** 0.1.1 read `name`, `is_enabled`, `toggle_state` and the rest once, when it created the element. 1.x asks Windows every time. To compare before and after, store the first value in a variable.
- **A missing element raises `ElementNotFound`** from `flaui.lib.exceptions`.

### Migration checklist

- [ ] Move to Python 3.11+.
- [ ] Add `setup_pythonnet_bridge()` as the first import-time call.
- [ ] Replace old entry points with `flaui.modules.automation.Automation`.
- [ ] Replace the [old names](<#0x-names-and-their-1x-replacements>), and PascalCase calls on raw C\# objects.
- [ ] Update assertions to compare against **enums** and wrapped types.
- [ ] Catch the new [Python exceptions](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/exceptions/index.md>) instead of raw .NET errors.
- [ ] Re-run against [Basics](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/basics/index.md>) to confirm the flow.

## Changes since the 1.0 betas

Before 1.0 final, several names that only ever shipped in the 1.0.0bN pre-releases were made consistently snake\_case, or had typos fixed. They were renamed outright, with **no deprecated aliases**, because no stable release ever carried the old names. If you wrote tests against a 1.0 beta, update them with this table. (This does not affect 0.x users, who are re-onboarding anyway.)

| Beta name | Final name |
| --- | --- |
| `Retry.While`, `WhileNot`, `WhileTrue`, `WhileFalse`, `WhileNull`, `WhileNotNull`, `WhileEmpty`, `WhileException` | `Retry.while_`, `while_not`, `while_true`, `while_false`, `while_null`, `while_not_null`, `while_empty`, `while_exception` |
| `Retry.IsTimeOutReached` | `Retry.is_timeout_reached` |
| `condition.And(b)`, `.Or(b)`, `.Not()` | `condition.and_(b)`, `.or_(b)`, `.not_()`, or the operators `a & b`, `a \\| b`, `~a` |
| `condition.Not(b)` (meant *a AND NOT b*) | `a & ~b` |
| `condition.Equals(other)` / `condition.ToString()` | `condition.equals(other)` / `condition.to_string()` |
| `PropertyCondition.Property` / `.Value` / `.PropertyConditionFlags` | `.property` / `.value` / `.property_condition_flags` |
| `ConditionFactory(raw_cf=...)`, `.raw_cf` | `raw_condition_factory` |
| `Wait.until_responsive_hwnd(hWnd=..., timeout=...)` | `Wait.until_responsive_hwnd(hwnd=..., timeout_in_secs=...)` |
| `Wait.until_input_is_processed(wait_timeout_in_secs=...)` | `Wait.until_input_is_processed(timeout_in_secs=...)` |
| `Rectangle.interset(...)` | `Rectangle.intersect(...)` |
| `Application.launch_store_app(app_user_model_ltd=...)` | `launch_store_app(app_user_model_id=...)` |
| `Application.wait_while_busy(time_out=...)`, `wait_while_main_handle_is_missing(time_out=...)` | `timeout=...` (still milliseconds) |
| `AutomationElement.is_property_supported_direct(property=...)` | `is_property_supported_direct(property_id=...)` |
| `TextRange.compare(range=...)` | `TextRange.compare(other=...)` |
| `Calendar.select_date(date=...)`, `Calendar.add_to_selection(date=...)`, `TypeCast.cs_datetime(date=...)` | `value=...` |
| `ColorData.cs_object`, `ColorData(cs_object=...)` | `ColorData.raw_value`, `ColorData(raw_value=...)` |
| `CacheRequest(_cs_instance=...)`, `CacheRequest(automation)` | `CacheRequest(raw_cache_request=...)`, `CacheRequest()` |
| `ComboBox.select(index)` raising `SystemException` for a missing index | raises `ElementNotFound` |
| `Point(5)` (one packed `int`) | `Point(raw_value=5)`; `Point(10, 20)`, `Size(30, 40)` and `Rectangle(10, 20, 30, 40)` now work |
| `flaui.lib.config.VideoRecordingMode` | Removed (it had no consumer); configure recording in your own test framework. |

Also changed:

- `AutomationProperty.to_string` is now a method: write `prop.to_string()`.
- `Application.launch`, `launch_store_app`, `attach` and `attach_or_launch` return the `Application` instead of `None`. `Application.launch_new(...)` and `Application.attach_to(...)` are classmethod factories that return a new instance.
- `double_click`, `right_click` and `right_double_click` gained a `post_wait=` argument, like `click`.
- On displays scaled above 100%, UIA3 coordinates are now always real pixels, as they already were with UIA2. Before, they were scaled down until the first screenshot. Set `FLAUI_DPI_AWARE=0` for the old behaviour.
- Timeouts are in **milliseconds** except the `Wait` helpers, whose parameters end in `_secs`.

### Identifiers, enums and TimeSpans now cross the boundary typed

These properties and methods used to hand back raw C\# objects and now return Python types (GH-85, batch 4). Code that only read the values and compared them with Python enums is unaffected; code that called C\# members on the old return value needs the changes below.

| API | Before | Now | Migration |
| --- | --- | --- | --- |
| `CacheRequest.tree_scope`, `automation_element_mode` | raw C\# enum | `TreeScope` / `AutomationElementMode` | Compare with the Python enums |
| `CacheRequest.tree_filter` | raw C\# condition | Python condition (`TrueCondition`, `AndCondition`, ...) | Use `.cs_condition` for the raw value |
| `CacheRequest.patterns`, `properties` | raw C\# collection of ids | `List[PatternId]` / `List[PropertyId]` | `.Id` becomes `.id`, `.Name` becomes `.name`; `.raw` is the C\# id |
| `CacheRequest.force_no_cache()` | raw `IDisposable` | context manager | `with CacheRequest.force_no_cache(): ...` |
| `AutomationElement.cached_children`, `cached_parent` | raw C\# array / element | `List[AutomationElement]` / `Optional[AutomationElement]` | Use `.raw_element` for the C\# object |
| `AutomationElement.get_supported_patterns()`, `get_supported_patterns_direct()` | raw C\# `PatternId` list | `List[PatternId]` | `.Id` becomes `.id` |
| `AutomationElement.get_supported_properties_direct()` | raw C\# `PropertyId` list | `List[PropertyId]` | `.Id` becomes `.id` |
| `AutomationProperty.property_id` | `int` (hinted `str`) | `PropertyId` | Use `.id` for the integer |
| `AutomationProperty.try_get_value()` | raw `(bool, value)` | `(bool, converted value)` | Enums, `Point`, `Rectangle` and elements are wrapped like `.value` |
| `AutomationProperty.cast_to_py_wrapper` | left `AutomationElement` raw | wraps it as `AutomationElement` | Use `.raw_element` for the C\# object |
| `TextRange.get_attribute_value()` | raw value | converted like `AutomationProperty.value` | The "mixed" sentinel is still returned raw |
| `Application.close_timeout` | raw `TimeSpan`; setting an `int` raised | `int` milliseconds | Also takes a `timedelta` or a raw `TimeSpan` |
| `ComboBox.animation_duration` | raw `TimeSpan` | `int` milliseconds | Matches the setter; `.TotalMilliseconds` becomes the value itself |
| `AutomationBase.transaction_timeout`, `connection_timeout` | raw `TimeSpan` | `int` milliseconds | Setters take milliseconds, a `timedelta` or a raw `TimeSpan` |
| Event callbacks: `register_automation_event`, `register_property_changed_event` | raw `EventId` / `PropertyId` | `EventId` / `PropertyId` wrappers | `.Id` becomes `.id` |

Also accepted now:

- `is_pattern_supported`, `is_pattern_supported_direct`, `is_property_supported_direct`, `get_current_metadata_value`, `ItemContainerPattern.find_item_by_property` and `TextRange.get_attribute_value` accept the wrapper **or** the raw C\# id.
- `AccessibilityTextResolver.get_role_text` / `get_state_text` / `get_state_bit_text` accept `AccessibilityRole` / `AccessibilityState` members or plain integers, as well as raw C\# values.
- `TypeCast.cs_timespan` accepts milliseconds, a `timedelta` or a `TimeSpan`; the new `TypeCast.py_timespan_ms` goes the other way.

The C\# notification, structure-changed and text-edit callbacks, `connection_recovery_behavior` and `coalesce_events` were already converted to Python enums by the Definitions work (GH-157). `ObjectModelPattern.get_underlying_object_model()` stays raw on purpose: its type is defined by the application.

## Migrating from FlaUI C

The Python API is a **1:1 port** of FlaUI. Class names, the element hierarchy, and the find → convert → act workflow are all the same, so most C\# code translates line by line. The docs show the C\# next to the Python in tabs throughout. Start with [Basics](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/basics/index.md>) and the [Element Cookbook](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/examples/element-cookbook/index.md>), and keep the [C\# Parity Map](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/parity/index.md>) open for anything not covered here.

### Side by side

```
from flaui.lib.pythonnet_bridge import setup_pythonnet_bridge

setup_pythonnet_bridge()  # 1. load the FlaUI assemblies first

from flaui.lib.enums import UIAutomationTypes
from flaui.modules.automation import Automation

with Automation(UIAutomationTypes.UIA3) as automation:  # 2. `with` replaces `using`
    automation.application.launch(r"C:\path\to\App.exe")
    window = automation.application.get_main_window(automation)
    cf = automation.cf

    text_box = window.find_first_descendant(cf.by_automation_id("TextBox")).as_text_box()
    text_box.text = "hello"  # 3. PascalCase -> snake_case, properties stay properties
```

```
using FlaUI.Core;
using FlaUI.UIA3;

using var automation = new UIA3Automation();
using var app = Application.Launch(@"C:\path\to\App.exe");
var window = app.GetMainWindow(automation);
var cf = automation.ConditionFactory;

var textBox = window.FindFirstDescendant(cf.ByAutomationId("TextBox")).AsTextBox();
textBox.Text = "hello";
```

### Translation table

| C\# FlaUI | FlaUI for Python | Notes |
| --- | --- | --- |
| `using FlaUI.UIA3;` | `setup_pythonnet_bridge()`, then `from flaui... import ...` | The bridge call must come before any C\#-backed import. |
| `new UIA3Automation()` / `new UIA2Automation()` | `Automation(UIAutomationTypes.UIA3)` / `UIA2` | `automation.automation_base` is the typed facade; `automation.cs_automation` is the raw C\# object. |
| `Application.Launch(path)` → `app` | `automation.application.launch(path)` | Returns the `Application`, so calls chain. It also lives on `automation.application`. |
| `Application.LaunchStoreApp(aumid)` | `automation.application.launch_store_app(aumid)` |  |
| `Application.Attach(name)` | `automation.application.attach(name)` |  |
| `app.GetMainWindow(automation)` | `automation.application.get_main_window(automation)` |  |
| `automation.ConditionFactory` | `automation.cf` |  |
| `FindFirstDescendant(cf => cf.ByName("OK"))` | `find_first_descendant(cf.by_name("OK"))` | Pass a condition, not a lambda. |
| `FindFirst…` returns `null` | raises `ElementNotFound` | Poll with `Retry.while_exception` instead of `Retry.while_null`. |
| `FindAll…` returns `AutomationElement[]` | returns `AutomationElementCollection` (a `list`) | Adds `.first`, `.filter`, `.where`. |
| `.AsButton()`, `.AsTextBox()`, … | `.as_button()`, `.as_text_box()`, … |  |
| `element.Name`, `checkBox.ToggleState` | `element.name`, `check_box.toggle_state` | Properties stay properties, renamed to snake\_case. |
| `button.Invoke()`, `tab.SelectTabItem(1)` | `button.invoke()`, `tab.select_tab_item(1)` | Methods stay methods, renamed to snake\_case. |
| `a.And(b)`, `a.Or(b)`, `a.Not()` | `a & b`, `a \\| b`, `~a` (or `a.and_(b)`, `a.or_(b)`, `a.not_()`) |  |
| `TrueCondition.Default`, `FalseCondition.Default` | `ConditionFactory.true_condition()`, `ConditionFactory.false_condition()` | Also `TrueCondition.default()` / `FalseCondition.default()`. |
| `TimeSpan.FromSeconds(5)` | `5000` (int milliseconds) | Applies to `Retry` and `timeout=` arguments. |
| `Retry.WhileNull(...).Result` | `Retry.while_null(...)` | Python returns the value directly. |
| `Click(); Wait.UntilInputIsProcessed();` | `click(post_wait=True)` | `post_wait` is a Python addition. |
| `ToggleState.On`, `ControlType.Button` | `ToggleState.On`, `ControlType.Button` | Same enum names, from `flaui.core.definitions`. |
| .NET exceptions | [Python exceptions](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/exceptions/index.md>) | e.g. `PatternNotSupportedException`, `ElementNotFound`. |
| `using (cacheRequest.Activate())` | `with cache_request.activate():` |  |

### What Python adds

These have no direct C\# equivalent:

- **`post_wait=`** on input methods, so you don't need a separate wait call after a click.
- **`expect(element)`**: auto-waiting assertions, e.g. `expect(button).to_be_enabled()`. See [Pythonic API](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/pythonic-api/index.md#fluent-assertions-expect>).
- **Collection helpers** on `find_all_*` results.
- **Pydantic models and type hints** throughout, so your IDE autocompletes the API.

### Escape hatch

Anything not yet wrapped is still reachable. Every Python element exposes the underlying C\# object as `.raw_element`, and `automation.cs_automation` is the C\# automation. You can call FlaUI directly through PythonNet, then wrap the result back with `AutomationElement(raw_element=...)`. If you find yourself needing this, please [open an issue](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/issues>) so the gap can be closed.

## Need the old docs?

Pick the matching version from the selector in the header ([how docs are versioned](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/release-plan/index.md#documentation-versioning>)). The **`stable`** alias always points at the latest released version; **`latest`** tracks `master`.
