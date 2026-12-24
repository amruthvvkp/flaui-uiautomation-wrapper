"""Entry points that used to leak raw .NET exceptions now raise ``flaui.lib.exceptions`` types (GH-85 batch 2).

Each case makes the underlying C# call raise a real .NET exception and asserts the Python wrapper
re-raises the translated Python equivalent (and not the raw ``System`` type).
"""

from __future__ import annotations

import sys
import types
from typing import Any, Callable
from unittest.mock import MagicMock

from FlaUI.Core.Exceptions import ElementNotAvailableException as CSElementNotAvailable  # type: ignore
import pytest

from flaui.core import cache_request as cache_module, input as input_module
from flaui.core.application import Application
from flaui.core.cache_request import CacheRequest
from flaui.core.condition_factory import ConditionFactory, PropertyCondition
from flaui.core.identifiers import PatternId, PropertyId
from flaui.core.input import Interpolation, Keyboard, Mouse, Touch, Wait
from flaui.core.patterns.automation_pattern import AutomationPattern
from flaui.core.patterns.patterns import Patterns
from flaui.core.patterns.pattern_base import PatternBase
from flaui.core.tools import AccessibilityTextResolver, ItemRealizer, WindowsStoreAppLauncher
from flaui.core.xpath_navigator import AutomationElementXPathNavigator
from flaui.lib.collections import TypeCast
from flaui.lib.exceptions import ElementNotAvailableException, SystemException


def _boom() -> Exception:
    """Return a fresh raw .NET ``ElementNotAvailableException``."""
    return CSElementNotAvailable("gone")


def _raises_on_attr(attr: str) -> Any:
    """Return an object whose ``attr`` read raises a raw .NET exception."""

    class _Obj:
        def __getattr__(self, name: str) -> Any:
            raise _boom()

        def __setattr__(self, name: str, value: Any) -> None:
            raise _boom()

    return _Obj()


def _app_raising() -> Application:
    """Return an ``Application`` whose C# backing object raises on every member."""
    app = Application()
    app.raw_application = _raises_on_attr("x")
    return app


APPLICATION_CASES: list[tuple[str, Callable[[Application], Any]]] = [
    ("name", lambda a: a.name),
    ("process_id", lambda a: a.process_id),
    ("is_store_app", lambda a: a.is_store_app),
    ("has_exited", lambda a: a.has_exited),
    ("main_window_handle", lambda a: a.main_window_handle),
    ("exit_code", lambda a: a.exit_code),
    ("close_timeout", lambda a: a.close_timeout),
    ("close_timeout_setter", lambda a: setattr(a, "close_timeout", 5)),
    ("kill", lambda a: a.kill()),
    ("dispose", lambda a: a.dispose()),
    ("close", lambda a: a.close()),
    ("attach", lambda a: a.attach(1)),
    ("launch_store_app", lambda a: a.launch_store_app("x")),
    ("wait_while_busy", lambda a: a.wait_while_busy()),
    ("wait_while_main_handle_is_missing", lambda a: a.wait_while_main_handle_is_missing()),
]


@pytest.mark.parametrize(("label", "call"), APPLICATION_CASES, ids=[c[0] for c in APPLICATION_CASES])
def test_application_translates_csharp_errors(label: str, call: Callable[[Application], Any]) -> None:
    """E-1: every ``Application`` member raises translated exceptions, not raw .NET ones."""
    with pytest.raises(ElementNotAvailableException):
        call(_app_raising())


def test_application_get_main_window_translates_final_error(monkeypatch: pytest.MonkeyPatch) -> None:
    """A-9: ``get_main_window`` raises the translated error when ``GetMainWindow`` keeps failing."""
    app = Application()
    fake = MagicMock()
    fake.HasExited = False
    fake.ProcessId = 1
    fake.MainWindowHandle = 1
    fake.GetMainWindow.side_effect = _boom()
    fake.WaitWhileMainHandleIsMissing.return_value = True
    app.raw_application = fake
    monkeypatch.setattr("flaui.core.application._main_window_timeout_ms", lambda _a: 300)
    monkeypatch.setattr("flaui.core.application._coerce_cs_automation", lambda a: a)
    with pytest.raises(ElementNotAvailableException):
        app.get_main_window(MagicMock())


def test_application_get_all_top_level_windows_translates() -> None:
    """E-1: ``get_all_top_level_windows`` translates C# errors."""
    app = Application()
    fake = MagicMock()
    fake.GetAllTopLevelWindows.side_effect = _boom()
    app.raw_application = fake
    with pytest.raises(ElementNotAvailableException):
        app.get_all_top_level_windows(_FakeAutomation())


class _FakeAutomation:
    """Automation stand-in exposing ``cs_automation`` for ``_coerce_cs_automation``."""

    cs_automation = object()


def test_application_launch_and_attach_or_launch_translate() -> None:
    """E-1: ``launch``/``attach_or_launch`` surface translated errors from the C# launch call."""
    app = Application()
    fake = MagicMock()
    fake.Launch.side_effect = _boom()
    fake.AttachOrLaunch.side_effect = _boom()
    app.raw_application = fake
    with pytest.raises(ElementNotAvailableException):
        app.launch("x.exe")
    with pytest.raises(ElementNotAvailableException):
        app.attach_or_launch("x.exe")


class _AllRaise:
    """Stand-in for a static C# class: every method call and property read raises."""

    def __getattr__(self, name: str) -> Any:
        if name.startswith("__"):
            raise AttributeError(name)
        if name[0].isupper() and name[1:2].islower() and name in {"AreButtonsSwapped", "Position"}:
            raise _boom()

        def _call(*_a: Any, **_k: Any) -> Any:
            raise _boom()

        return _call


INPUT_CASES: list[tuple[str, str, Callable[[], Any]]] = [
    ("CSKeyboard", "Keyboard.type_key", lambda: Keyboard.type_key(_key())),
    ("CSKeyboard", "Keyboard.press", lambda: Keyboard.press(_key())),
    ("CSKeyboard", "Keyboard.release", lambda: Keyboard.release(_key())),
    ("CSKeyboard", "Keyboard.pressing", lambda: Keyboard.pressing([_key()])),
    ("CSMouse", "Mouse.are_buttons_swapped", lambda: Mouse.are_buttons_swapped()),
    ("CSMouse", "Mouse.move_by", lambda: Mouse.move_by(1, 1)),
    ("CSMouse", "Mouse.click", lambda: Mouse.click()),
    ("CSMouse", "Mouse.scroll", lambda: Mouse.scroll(1)),
    ("CSTouch", "Touch.tap", lambda: Touch.tap()),
    ("CSWait", "Wait.until_responsive", lambda: Wait.until_responsive(MagicMock(spec=[]))),
    ("CSWait", "Wait.until_responsive_hwnd", lambda: Wait.until_responsive_hwnd(1)),
]


def _key() -> Any:
    """Return an arbitrary virtual key."""
    from flaui.core.windows_api import VirtualKeyShort

    return list(VirtualKeyShort)[0]


@pytest.mark.parametrize(("cs_name", "label", "call"), INPUT_CASES, ids=[c[1] for c in INPUT_CASES])
def test_input_translates_csharp_errors(
    monkeypatch: pytest.MonkeyPatch, cs_name: str, label: str, call: Callable[[], Any]
) -> None:
    """E-2: ``Keyboard``/``Mouse``/``Touch``/``Wait`` raise translated exceptions."""
    monkeypatch.setattr(input_module, cs_name, _AllRaise())
    with pytest.raises(ElementNotAvailableException):
        call()


def test_interpolation_translates_csharp_errors(monkeypatch: pytest.MonkeyPatch) -> None:
    """E-2: ``Interpolation.execute_single`` translates C# errors."""
    monkeypatch.setattr(input_module, "CSInterpolation", _AllRaise())
    from flaui.lib.system.drawing import Point

    with pytest.raises(ElementNotAvailableException):
        Interpolation.execute_single(lambda _p: None, Point(raw_value=(0, 0)), Point(raw_value=(1, 1)), 10, 5)


def test_pressed_keys_release_translates() -> None:
    """E-2: ``PressedKeys.release`` translates a failing ``Dispose``."""
    disposable = MagicMock()
    disposable.Dispose.side_effect = _boom()
    with pytest.raises(ElementNotAvailableException):
        input_module.PressedKeys(disposable).release()


def _pattern_property_cases() -> list[str]:
    """Return the names of every ``Patterns`` property."""
    return [n for n, v in vars(Patterns).items() if isinstance(v, property)]


@pytest.mark.parametrize("name", _pattern_property_cases())
def test_patterns_properties_translate(name: str) -> None:
    """E-3: every ``Patterns.<pattern>`` property translates a stale-element error."""
    patterns = Patterns(raw_patterns=_raises_on_attr(name))
    with pytest.raises(ElementNotAvailableException):
        getattr(patterns, name)


@pytest.mark.parametrize("attr", ["is_supported", "pattern", "pattern_or_default"])
def test_automation_pattern_translates(attr: str) -> None:
    """A-8/E-4: ``AutomationPattern`` members raise translated exceptions."""
    pattern = AutomationPattern(raw_automation_pattern=_raises_on_attr(attr), pattern_type=PatternBase)
    with pytest.raises(ElementNotAvailableException):
        getattr(pattern, attr)


def test_property_condition_members_translate() -> None:
    """E-5: ``PropertyCondition`` members translate C# errors."""
    for attr in ("property", "property_condition_flags", "value"):
        cond = PropertyCondition.model_construct(cs_condition=_raises_on_attr(attr))
        with pytest.raises(ElementNotAvailableException):
            getattr(cond, attr)


def test_condition_factory_builders_translate() -> None:
    """E-5: ``ConditionFactory`` builders translate C# errors."""
    cf = ConditionFactory.model_construct(raw_condition_factory=_raises_on_attr("x"))
    for call in (cf.menu, cf.grid, cf.horizontal_scroll_bar, cf.vertical_scroll_bar, lambda: cf.by_name("x")):
        with pytest.raises(ElementNotAvailableException):
            call()


def test_cache_request_members_translate(monkeypatch: pytest.MonkeyPatch) -> None:
    """E-6: ``CacheRequest`` members and classmethods translate C# errors."""
    request = CacheRequest(raw_cache_request=_raises_on_attr("x"))
    for attr in ("automation_element_mode", "tree_filter", "tree_scope", "patterns", "properties"):
        with pytest.raises(ElementNotAvailableException):
            getattr(request, attr)
    with pytest.raises(ElementNotAvailableException):
        with request.activate():
            pass
    monkeypatch.setattr(cache_module, "CSCacheRequest", _AllRaise())
    for call in (CacheRequest.pop, lambda: CacheRequest.push(request)):
        with pytest.raises(ElementNotAvailableException):
            call()
    with pytest.raises(ElementNotAvailableException):
        with CacheRequest.force_no_cache():
            pass


def test_identifier_members_translate() -> None:
    """E-7: ``IdentifierBase.id``/``name`` and ``PatternId.availability_property`` translate errors."""
    ident = PropertyId.model_construct(raw=_raises_on_attr("x"))
    for attr in ("id", "name"):
        with pytest.raises(ElementNotAvailableException):
            getattr(ident, attr)
    with pytest.raises(ElementNotAvailableException):
        _ = PatternId.model_construct(raw=_raises_on_attr("x")).availability_property


def _fake_module(monkeypatch: pytest.MonkeyPatch, name: str, **attrs: Any) -> None:
    """Register a stand-in for the C# namespace module ``name`` so late ``from X import Y`` picks it up."""
    monkeypatch.setitem(sys.modules, name, types.SimpleNamespace(**attrs))


def test_tools_translate(monkeypatch: pytest.MonkeyPatch) -> None:
    """E-8: ``tools`` helpers translate C# errors."""
    _fake_module(
        monkeypatch,
        "FlaUI.Core.Tools",
        ItemRealizer=_AllRaise(),
        AccessibilityTextResolver=_AllRaise(),
        WindowsStoreAppLauncher=_AllRaise(),
    )
    element = MagicMock()
    with pytest.raises(ElementNotAvailableException):
        ItemRealizer.realize_items(element)
    with pytest.raises(ElementNotAvailableException):
        AccessibilityTextResolver.get_role_text(1)
    with pytest.raises(ElementNotAvailableException):
        AccessibilityTextResolver.get_state_text(1)
    with pytest.raises(ElementNotAvailableException):
        AccessibilityTextResolver.get_state_bit_text(1)
    with pytest.raises(ElementNotAvailableException):
        WindowsStoreAppLauncher.launch("x")


def test_xpath_navigator_from_element_translates(monkeypatch: pytest.MonkeyPatch) -> None:
    """E-9: ``from_element`` translates C# errors."""

    def _raise(*_a: Any, **_k: Any) -> Any:
        raise _boom()

    _fake_module(monkeypatch, "FlaUI.Core", AutomationElementXPathNavigator=_raise)
    with pytest.raises(ElementNotAvailableException):
        AutomationElementXPathNavigator.from_element(MagicMock())


def test_type_cast_translates_dotnet_errors() -> None:
    """E-11: ``TypeCast.cs_timespan``/``cs_datetime`` translate .NET failures to ``SystemException``."""
    with pytest.raises(SystemException):
        TypeCast.cs_timespan(float("nan"))
    with pytest.raises(SystemException):
        TypeCast.cs_timespan(1e30)
