# Test design tips

Patterns that keep a UI automation suite readable, fast and dependable as it grows. Each section explains *why* the pattern matters and shows how this project's own test suite uses it.

> [!TIP]
>
> **Every Python snippet on this page runs**
>
> The snippets come from the runnable suites under [`examples/`](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/tree/master/examples>): `examples/pytest/app_map.py`, `app_settings.py`, `test_name_mapping.py`, `test_coordinates.py` and `conftest.py`, plus the unittest and behave suites.
>
> ```
> uv run pytest examples/pytest/test_name_mapping.py -v
> ```

## Build a name map for your elements

A **name map**, also called page objects, gives every element your tests touch a readable name and keeps its locator in exactly **one** place. Tests then read like the UI (`app.simple.accept_terms.toggle()`) instead of like a query.

**Why it matters:**

- **Locators change.** When a developer renames an AutomationId, you fix one line in the map, not every test that uses it.
- **Navigation lives in one place.** "This control is on the second tab" is written once, in the map, instead of each test switching tabs before it finds anything.
- **Your IDE helps.** Properties return typed elements (`TextBox`, `CheckBox`, ...), so you get autocompletion for `.text`, `.toggle()`, and so on.
- **The same tests run against different builds.** If two apps have the same screens, give each its own map with the same property names and run one set of tests against both.

### A map built on pydantic

```
from flaui.core.automation_elements import Button, CheckBox, Grid, Tab, TabItem, TextBox, Tree, Window
from flaui.core.condition_factory import ConditionFactory
from flaui.core.definitions import ControlType
from pydantic import BaseModel, ConfigDict


class PageMap(BaseModel):
    """Base for every page: holds the window and finds elements *when they are used*."""

    # FlaUI elements are pydantic models wrapping C# objects; allow them as fields.
    model_config = ConfigDict(arbitrary_types_allowed=True)

    window: Window

    @property
    def cf(self) -> ConditionFactory:
        """The condition factory, shared by every locator on the page."""
        return self.window.condition_factory

    def _tab(self, name: str) -> TabItem:
        """Select a tab page by name (if it isn't already) and return it."""
        tab = self.window.find_first_descendant(self.cf.by_control_type(ControlType.Tab)).as_tab()
        item = tab.find_first_child(self.cf.by_name(name)).as_tab_item()
        if not item.is_selected:
            item.select()
        return item


class SimpleControlsPage(PageMap):
    """The "Simple Controls" tab."""

    @property
    def page(self) -> TabItem:
        """The tab page itself; selecting it is part of finding it."""
        return self._tab("Simple Controls")

    @property
    def name_box(self) -> TextBox:
        """Free-text input."""
        return self.page.find_first_descendant(self.cf.by_automation_id("TextBox")).as_text_box()

    @property
    def accept_terms(self) -> CheckBox:
        """Two-state checkbox (found by its label, as it has no AutomationId)."""
        return self.page.find_first_descendant(self.cf.by_name("Test Checkbox")).as_check_box()

    @property
    def invoke_button(self) -> Button:
        """Button that renames itself to "Invoked!" when invoked."""
        return self.page.find_first_descendant(self.cf.by_automation_id("InvokableButton")).as_button()


class ComplexControlsPage(PageMap):
    """The "Complex Controls" tab."""

    @property
    def page(self) -> TabItem:
        """The tab page itself; selecting it is part of finding it."""
        return self._tab("Complex Controls")

    @property
    def tree(self) -> Tree:
        """Three-level tree."""
        return self.page.find_first_descendant(self.cf.by_automation_id("treeView1")).as_tree()

    @property
    def key_value_grid(self) -> Grid:
        """Two-column grid ("Key", "Value")."""
        return self.page.find_first_descendant(self.cf.by_automation_id("listView1")).as_grid()


class TestAppMap(PageMap):
    """Root of the map: one attribute per page."""

    __test__ = False  # not a pytest test class, despite the name

    @property
    def tabs(self) -> Tab:
        """The tab control that hosts every page."""
        return self.window.find_first_descendant(self.cf.by_control_type(ControlType.Tab)).as_tab()

    @property
    def simple(self) -> SimpleControlsPage:
        """Simple Controls page."""
        return SimpleControlsPage(window=self.window)

    @property
    def complex(self) -> ComplexControlsPage:
        """Complex Controls page."""
        return ComplexControlsPage(window=self.window)
```

```
public class SimpleControlsPage(Window window)
{
    private ConditionFactory Cf => window.ConditionFactory;

    public TextBox NameBox =>
        window.FindFirstDescendant(Cf.ByAutomationId("TextBox")).AsTextBox();
    public CheckBox AcceptTerms =>
        window.FindFirstDescendant(Cf.ByName("Test Checkbox")).AsCheckBox();
    public Button InvokeButton =>
        window.FindFirstDescendant(Cf.ByAutomationId("InvokableButton")).AsButton();
}
```

Hand the map to tests through a fixture, and have tests use only the map:

```
@pytest.fixture
def app(main_window: Window) -> TestAppMap:
    """The element map for the running app: tests talk to `app`, never to raw locators."""
    return TestAppMap(window=main_window)
```

```
app.simple.name_box.text = "Ada Lovelace"
app.simple.accept_terms.toggle()
app.simple.invoke_button.invoke()

headers = [c.name for c in app.complex.key_value_grid.header.columns]  # switches tab itself
```

### Find elements when they're used, not when the map is built

Each property runs its lookup **every time** you read it. Don't store found elements on the map, or in a session fixture:

```
first = app.simple.name_box
_ = app.complex.tree  # switching tabs can rebuild the Simple Controls subtree...
second = app.simple.name_box  # ...but the property simply finds the box again
```

A stored element points at one specific UI Automation node. That node goes stale when the app rebuilds that part of its UI: after switching tabs, closing a dialog, re-rendering a list, or restarting the app. Reading a stale element raises a COM error or `ElementNotFound`. A fresh lookup costs a few milliseconds ([measured](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/performance/index.md#element-name-maps-cost-nothing-extra>)), which is a good trade for never hitting a stale reference. The objects that are safe to keep are the ones that live as long as the app does: the `Automation`, the `Application`, and the main `Window`.

### Tips for the map itself

- **Name properties after what they mean** (`accept_terms`), not after their ID (`checkbox_17`).
- **Use the most stable locator.** AutomationId first, then Name (which changes with the UI language), then ControlType. If you can, ask the developers to add AutomationIds; that is the biggest single improvement to test stability.
- **Return the specific type.** `.as_text_box()`, `.as_check_box()`, and so on, so callers don't have to.
- **One class per screen or dialog.** Create a dialog's map when the dialog opens, for example from `window.modal_windows[0]`, rather than finding the dialog in advance.
- **Keep assertions out of the map.** The map finds and returns elements; tests decide what is correct.

### How this project does it

The project's own suite keeps one map per test app in [`tests/test_utilities/elements/`](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/tree/master/tests/test_utilities/elements>): `wpf_application/` and `winforms_application/`. Each has a class per tab (`simple_controls.py`, `complex_controls.py`, `menu.py`, ...) and a root map that `get_wpf_application_elements(main_window)` builds.

Both maps expose the **same property names**. The class-scoped `test_application` fixture in `tests/conftest.py` returns the right map for each combination of WPF / WinForms and UIA2 / UIA3, so a single test runs on all four. Tab pages select themselves inside their `parent_element` property, which is the navigation-in-the-map rule in practice.

> [!NOTE]
>
> **`BaseModel` for maps, `BaseSettings` for configuration**
>
> The project's maps currently subclass pydantic-settings' `BaseSettings`. That works, but `BaseSettings` also reads environment variables for every field, so a variable named `PROCESS_NAME` would quietly override the map's `process_name` field. The example above uses a plain `BaseModel` with `arbitrary_types_allowed=True`, which validates the fields without reading the environment. Keep `BaseSettings` for real configuration, covered next.

## When an element can't be found

Some applications draw their own controls, or give every control the same empty name and no AutomationId. Try these in order, and use coordinates only when the first two don't work.

### 1\. Find it without its attributes

An element with no useful name still has a type, a parent and a position. Search inside the nearest element you *can* find, then pick by type and order:

```
from flaui.core.definitions import ControlType

boxes = window.find_all_descendants(cf.by_control_type(ControlType.CheckBox))
topmost = min(boxes, key=lambda box: box.bounding_rectangle.top)
```

[`by_class_name` and `by_framework_id`](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/condition_factory/index.md>) and [XPath](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/advanced/index.md#xpath>) are worth a try too. If the tree looks wrong, try the other backend: [UIA2 and UIA3](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/uia2-uia3/index.md>) often expose different things for the same window.

### 2\. Click relative to an element you can find

When the control isn't in the tree at all, measure from its closest neighbour or container. Fractions of the size keep working when the window is moved or resized, which fixed screen coordinates don't:

```
def point_in(element: AutomationElement, across: float, down: float) -> Point:
    """Return a screen point inside an element, as fractions of its width and height.

    :param element: An element that can be found reliably.
    :param across: 0.0 is the left edge, 1.0 the right edge.
    :param down: 0.0 is the top edge, 1.0 the bottom edge.
    :return: The point, in screen coordinates.
    """
    box = element.bounding_rectangle  # read it now: the window may have moved
    return Point(box.x + box.width * across, box.y + box.height * down)
```

```
from flaui.core.input import Mouse

Mouse.click(point_in(anchor, 0.9, 0.5), post_wait=True)  # near the right edge
```

If the container grows but the control keeps its size, such as a button pinned to the right edge, use a fixed distance from that edge instead: `Point(box.right - 20, box.center().y)`.

### 3\. Work out the numbers

Run the point picker, and move the mouse over the control within three seconds:

```
uv run python examples/scripts/pick_point.py
```

It prints what UI Automation sees at the mouse, then each parent around it, with the mouse position as a fraction of each one's size:

```
Point(1066, 390)
Edit         id='TextBox' name='' across=0.90 down=0.52
Tab          id='' name='' across=0.90 down=0.13
Window       id='' name='FlaUI WPF Test App' across=0.89 down=0.21
```

Choose the closest line with an AutomationId or a stable name, and pass its `across` and `down` values to `point_in`. If the first line is the control itself, you can find it after all.

### Keep coordinates dependable

- **Work the point out just before you use it.** Never store one between steps, or in the name map as a constant. Put the calculation in the map, next to the other locators.
- **Check what is there.** `from_point` returns the element at a point, so a covered or moved window fails with a clear message instead of a click on the wrong thing:

  ```
  target = point_in(anchor, 0.9, 0.5)
  found = automation.automation_base.from_point(target)
  print(target, found.control_type, found.automation_id)
  ```
- **Bring the window to the front first**, with `window.set_foreground()`. A real click lands on whatever is on top.
- **Coordinates are real pixels**, whatever the display scaling. A button that looks 100 pixels wide is 150 on a display set to 150%, which is one more reason to use fractions. Other tools may report scaled-down positions, so take the numbers from the point picker.
- **Ask for an AutomationId anyway.** It is a small change for the developers, and it replaces all of the above.

## Keep configuration in pydantic-settings

Put everything a run might change in one settings class: app paths, which automation stack to use, timeouts, and where to write artifacts. Values come from environment variables or a `.env` file, are converted to the right types, and are validated **once, at start-up**.

```
from flaui.lib.enums import UIAutomationTypes
from pydantic import Field, FilePath
from pydantic_settings import BaseSettings, SettingsConfigDict

REPO_ROOT = Path(__file__).resolve().parents[2]


class ExampleSettings(BaseSettings):
    """Everything a run might change, validated once at start-up."""

    # A prefix keeps unrelated environment variables (PATH, APP_PATH, ...) from leaking in.
    model_config = SettingsConfigDict(env_prefix="EXAMPLE_", env_file=".env", extra="ignore")

    # FilePath fails fast at start-up if the executable is missing, not mid-test.
    app_path: FilePath = REPO_ROOT / "test_applications" / "WPFApplication" / "WpfApplication.exe"
    app_title: str = "FlaUI WPF Test App"
    # "UIA2" / "UIA3" strings from the environment are converted to the enum for you.
    automation_type: UIAutomationTypes = UIAutomationTypes.UIA3
    launch_timeout_ms: int = Field(default=10_000, ge=1_000)
    artifacts_dir: Path = REPO_ROOT / "artifacts"


settings = ExampleSettings()  # created once at import; tests import this instance
```

**Why it matters:**

- **One suite, every environment.** CI sets `EXAMPLE_AUTOMATION_TYPE=UIA2` on a job, a developer sets `EXAMPLE_LAUNCH_TIMEOUT_MS` in their `.env`, and neither touches code:

  ```
  monkeypatch.setenv("EXAMPLE_AUTOMATION_TYPE", "UIA2")  # in CI: an env var on the job
  monkeypatch.setenv("EXAMPLE_LAUNCH_TIMEOUT_MS", "20000")

  configured = ExampleSettings()
  assert configured.automation_type is UIAutomationTypes.UIA2  # str -> enum
  assert configured.launch_timeout_ms == 20000  # str -> int
  ```
- **Mistakes surface early and clearly.** A wrong path or an out-of-range timeout fails before any test opens a window, and the error names each bad field:

  ```
  monkeypatch.setenv("EXAMPLE_APP_PATH", r"C:\does\not\exist.exe")
  monkeypatch.setenv("EXAMPLE_LAUNCH_TIMEOUT_MS", "50")  # below the ge=1000 floor

  with pytest.raises(ValidationError) as error:
      ExampleSettings()
  print(error.value)  # names both fields: app_path (path does not exist), launch_timeout_ms (>= 1000)
  ```

**Tips:**

- **Always set an `env_prefix`.** Without one, a field called `path` would read your `PATH` variable. FlaUI's own settings use `FLAUI_` for the same reason (see [Configuration](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/configuration/index.md#environment-variables>)).
- **Use pydantic's types to validate for you:** `FilePath` / `DirectoryPath` (must exist), enums (`UIAutomationTypes`), `Field(ge=...)` for ranges, and `SecretStr` for passwords, so they don't show up in logs or tracebacks.
- **Create the settings object once** and import it everywhere, as with `settings = ExampleSettings()`. In tests, build a fresh `ExampleSettings()` with `monkeypatch.setenv(...)` to try other values.
- **Don't commit `.env`.** Commit a `.env.example` that lists the variables instead.

### How this project does it

- [`tests/test_utilities/config.py`](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/blob/master/tests/test_utilities/config.py>) defines `TestSettings`, where both test-app paths are `FilePath`s, so a missing build fails at import time.
- [`flaui/lib/config.py`](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/blob/master/flaui/lib/config.py>) holds the library's own settings with the `FLAUI_` prefix.
- Every element and pattern wrapper in the library is a pydantic model. That's why constructing one around a missing element raises `ElementNotFound` straight away, instead of failing later with a confusing `None` error.

## Where to start the application

Most test frameworks let you run setup code at several levels: once per run, per file, per class, or per test. Where you launch the app is the biggest single factor in how fast your suite is and how far one failure spreads.

### What matters

1. **Set up the bridge before anything else.** `setup_pythonnet_bridge()` must run before the first FlaUI import that touches C\#. Put it at the very top of the file your framework loads first: `conftest.py` for pytest, `environment.py` for behave, or the top of the test module for unittest. If it runs too late, the C\# namespaces fail to import.
2. **Launching costs seconds; reusing the app costs isolation.** Starting an app and waiting for its window typically takes 1–3 s, so launching per test multiplies your run time. Sharing one app across tests is fast, but a test that leaves a dialog open, a checkbox ticked, or the wrong tab selected can break the tests after it.
3. **Cleanup must run even when setup or a test fails.** Use `yield` + `finally` (pytest), `addClassCleanup` (unittest), or `after_all` (behave), and kill the app if closing it fails. Otherwise a crashed run leaves copies running, and the next run may attach to the wrong one.
4. **Elements must not outlive the app they came from.** Keep the `Automation` and `Application` at the scope where you launch, and look elements up inside each test (see the [name map](<#find-elements-when-theyre-used-not-when-the-map-is-built>)).

### What matters less than you might think

- **Creating the `Automation` object** is cheap. What costs time is launching the app.
- **Creating map and page objects per test** is cheap, because they hold no elements. Build them in function-scoped fixtures.
- **Reusing one `ConditionFactory`** makes no measurable difference; take it from `automation.cf`.

### Choosing a scope

| Scope | Speed | Isolation | Use it when |
| --- | --- | --- | --- |
| Once per run (pytest `session`, behave `before_all`, unittest `setUpModule`) | Fastest | Lowest: tests share state | Most suites, together with a reset step between tests |
| Per file or class (pytest `module` / `class`, unittest `setUpClass`, behave `before_feature`) | Medium | Groups of tests are isolated from each other | Feature areas that change a lot of state |
| Per test (pytest `function`, unittest `setUp`, behave `before_scenario`) | Slowest | Full | Tests that close windows, crash the app, or test start-up itself |

A good default: **launch once per run, and reset to a known screen before each test.** This project's suite launches all four app/automation combinations once per session. Its class-scoped `test_application` fixture then clicks back to the **Simple Controls** tab, retrying up to five times, before handing over the map.

### Per framework

`conftest.py` sets up the bridge first, then launches the app once per session. `finally` makes sure the app is killed even if a test fails or the run is interrupted:

```
# isort: off  -- the bridge must be initialised before any C#-backed import is used.
from flaui.lib.pythonnet_bridge import setup_pythonnet_bridge

setup_pythonnet_bridge()

from flaui.core.automation_elements import Window
from flaui.core.condition_factory import ConditionFactory
from flaui.lib.enums import UIAutomationTypes
from flaui.modules.automation import Automation
import pytest

# isort: on

@pytest.fixture(scope="session")
def automation() -> Generator[Automation, None, None]:
    """Launch the WPF test application for the whole session and dispose it afterwards.

    :yield: A ready ``Automation`` instance with the application launched.
    """
    auto = Automation(UIAutomationTypes.UIA3)
    auto.application.launch(str(find_test_app()))
    auto.application.wait_while_main_handle_is_missing(3000)
    try:
        yield auto
    finally:
        auto.application.kill()
        auto.automation_base.dispose()
```

Build per-test objects (maps, the main window) in function-scoped fixtures on top of the session one, as `main_window` and `app` do.

`setUpClass` / `tearDownClass` share one app across a class:

```
@classmethod
def setUpClass(cls) -> None:
    """Launch the application once for every test in this class."""
    cls.automation = Automation(UIAutomationTypes.UIA3)
    cls.automation.application.launch(str(find_test_app()))
    cls.automation.application.wait_while_main_handle_is_missing(3000)
    cls.window = cls.automation.application.get_main_window(cls.automation)
    cls.cf = cls.automation.cf

@classmethod
def tearDownClass(cls) -> None:
    """Kill the application and dispose the automation."""
    cls.automation.application.kill()
    cls.automation.automation_base.dispose()
```

`tearDownClass` does **not** run if `setUpClass` raises after launching the app. For guaranteed cleanup, register it straight after launching with `cls.addClassCleanup(cls.automation.application.kill)`. Use `setUpModule` / `addModuleCleanup` to share one app across a whole module.

`environment.py` is loaded before the step modules, so set up the bridge at the top of that file. `before_all` launches once per run and stores everything on `context`:

```
def before_all(context) -> None:
    """Launch the application once for the whole behave run.

    :param context: The behave run context.
    """
    context.automation = Automation(UIAutomationTypes.UIA3)
    context.automation.application.launch(str(_find_test_app()))
    context.automation.application.wait_while_main_handle_is_missing(3000)
    context.window = context.automation.application.get_main_window(context.automation)
    context.cf = context.automation.cf
```

Use `before_feature` / `before_scenario` for narrower scopes, and reset UI state in `after_scenario`.

Launch in the suite's `setup(self, env)` and clean up in `teardown(self, env)`. See the [Testplan example](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/examples/testplan/index.md>). For isolation between groups of tests, put each group in its own `MultiTest`, with its own app.

### Capture evidence on failure

A screenshot of the moment a test failed often explains the failure on its own. Take it in a framework hook, so every test gets it without any changes to the tests:

```
@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo[None]) -> Generator[None, object, object]:
    """Save a screenshot of the whole screen when a test body fails.

    The file lands in ``artifacts/<test name>.png`` (git-ignored), ready to upload from CI. Only the
    ``call`` phase is captured, so failing fixtures and teardowns don't produce extra images.

    :param item: The test item being reported.
    :param call: Information about the phase that just ran.
    :yield: Control to pytest, which builds the report.
    :return: The test report.
    """
    report = yield
    if call.when == "call" and getattr(report, "failed", False):
        from flaui.core.capturing import Capture

        artifacts = Path("artifacts")
        artifacts.mkdir(exist_ok=True)
        safe_name = "".join(c if c.isalnum() or c in "-_." else "_" for c in item.name)
        try:
            with Capture.main_screen() as image:
                image.to_file(str(artifacts / f"{safe_name}.png"))
        except Exception as error:  # a broken screenshot must never hide the real failure
            item.add_report_section("call", "screenshot", f"could not capture screen: {error}")
    return report
```

```
def after_step(context, step) -> None:
    """Save a screenshot when a step fails, named after the scenario and step.

    :param context: The behave run context.
    :param step: The step that just ran.
    """
    if step.status == "failed":
        from flaui.core.capturing import Capture

        artifacts = Path("artifacts")
        artifacts.mkdir(exist_ok=True)
        name = "".join(c if c.isalnum() else "_" for c in f"{context.scenario.name}-{step.name}")
        with Capture.main_screen() as image:
            image.to_file(str(artifacts / f"{name}.png"))
```

Upload the `artifacts/` folder from CI (it's git-ignored). With [C\# logging](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/configuration/index.md#c-logging>) turned on, `caplog` and the pytest report add a text timeline next to the image.

## More tips

- **Prefer patterns to real input.** `invoke()`, `toggle()` and `text = ...` work through UI Automation patterns: they are fast, they work while the window is in the background, and nothing else on the desktop can interfere. Use the mouse and keyboard only when the app needs real input events.
- **Never `sleep()` to wait for the UI.** Use `post_wait=` on input, `Retry.while_false(...)` for a condition, or `expect(element).to_...()` for an assertion that waits. Each of these returns as soon as the UI is ready, and each fails with a clear message when it isn't.
- **Assert on enums, not strings.** `assert checkbox.toggle_state == ToggleState.On` keeps working when the UI language changes, and typos show up as errors.
- **Mark platform limitations instead of deleting tests.** The project uses `skip_if_matrix`, `platform_limitation` and `pytest-bug` markers so a known problem stays visible. See [Bug tracking](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/bug-tracking/index.md>).
- **Kill leftovers before the run.** A crashed or interrupted run can leave copies of the app running, and the next run may then attach to the wrong one. `tests/test_utilities/base.py` has a `force_close_test_application_process()` helper that ends stray test-app processes with `psutil`. Call something like it at the start of your session fixture.
- **Running several copies or workers?** See [Multiple instances](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/multi-instance/index.md>).
