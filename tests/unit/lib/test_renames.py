"""Tests for the batch-5 renames and signature changes (GH-85)."""

from datetime import date
from typing import Generator
from unittest.mock import MagicMock

import pytest

from flaui.core.application import Application
from flaui.core.automation_elements import AutomationElement, AutomationProperty, Calendar, DateTimePicker
from flaui.core.cache_request import CacheRequest
from flaui.core.condition_factory import ConditionFactory, PropertyCondition
from flaui.core.definitions import PropertyConditionFlags
from flaui.core.input import Wait
from flaui.core.text_range import TextRange
from flaui.core.tools import Retry
from flaui.lib.collections import TypeCast
from flaui.lib.enums import UIAutomationTypes
from flaui.lib.system.drawing import Color, ColorData, Rectangle
from flaui.modules.automation import Automation


@pytest.fixture(scope="module")
def automation() -> Generator[Automation, None, None]:
    """Yield a real UIA3 automation (no application needed), disposing it afterwards."""
    instance = Automation(UIAutomationTypes.UIA3)
    try:
        yield instance
    finally:
        instance.cs_automation.Dispose()


class TestConditions:
    """N-2 and the removal of ``And``/``Or``/``Not``."""

    def test_snake_case_members(self, automation: Automation) -> None:
        """``equals``, ``to_string``, ``property``, ``value`` and ``property_condition_flags`` work."""
        condition = automation.cf.by_name("OK")
        assert condition.equals(condition) is True
        assert "OK" in condition.to_string()
        assert condition.property is not None
        assert condition.value == "OK"
        assert condition.property_condition_flags == PropertyConditionFlags.None_

    def test_pascal_case_names_are_gone(self, automation: Automation) -> None:
        """The beta PascalCase names no longer exist."""
        condition = automation.cf.by_name("OK")
        for name in ("And", "Or", "Not", "Equals", "ToString", "Property", "Value", "PropertyConditionFlags"):
            assert not hasattr(condition, name)

    def test_raw_condition_factory(self, automation: Automation) -> None:
        """``ConditionFactory`` holds its C# object in ``raw_condition_factory``."""
        factory = automation.cf
        rebuilt = ConditionFactory(raw_condition_factory=factory.raw_condition_factory)
        assert isinstance(rebuilt.by_name("x"), PropertyCondition)


class TestRetry:
    """N-3: ``Retry`` snake_case names."""

    def test_while_family(self) -> None:
        """Every renamed polling helper returns promptly for an already-satisfied condition."""
        assert Retry.while_(lambda: 7, timeout=500, interval=10) == 7
        assert Retry.while_true(lambda: False, timeout=500, interval=10) is True
        assert Retry.while_false(lambda: True, timeout=500, interval=10) is True
        assert Retry.while_not(lambda: 0, timeout=500, interval=10) == 0
        assert Retry.while_null(lambda: 1, timeout=500, interval=10) == 1
        assert Retry.while_not_null(lambda: None, timeout=500, interval=10) is None
        assert Retry.while_empty(lambda: [1], timeout=500, interval=10) == [1]
        assert Retry.while_exception(lambda: 1, timeout=500, interval=10) == 1

    def test_is_timeout_reached(self) -> None:
        """``is_timeout_reached`` compares elapsed milliseconds."""
        assert Retry.is_timeout_reached(0.0, 1) is True

    def test_pascal_case_names_are_gone(self) -> None:
        """The beta PascalCase names no longer exist."""
        for name in ("While", "WhileNot", "WhileTrue", "WhileFalse", "WhileNull", "IsTimeOutReached"):
            assert not hasattr(Retry, name)


class TestSignatures:
    """N-5, N-7, N-8, P-7, D-6: renamed keyword arguments."""

    def test_wait_keywords(self) -> None:
        """``Wait`` helpers take ``hwnd`` and ``timeout_in_secs``."""
        assert Wait.until_responsive_hwnd(hwnd=1, timeout_in_secs=0.01) in (True, False)
        Wait.until_input_is_processed(timeout_in_secs=0.0)
        with pytest.raises(TypeError):
            Wait.until_responsive_hwnd(hWnd=1)  # type: ignore[call-arg]

    def test_application_keywords(self) -> None:
        """``launch_store_app``, ``wait_while_busy`` and ``wait_while_main_handle_is_missing`` keywords."""
        app = Application()
        fake = MagicMock()
        app.raw_application = fake
        app.launch_store_app(app_user_model_id="id")
        fake.LaunchStoreApp.assert_called_with("id", None)
        app.wait_while_busy(timeout=5)
        app.wait_while_main_handle_is_missing(timeout=5)
        with pytest.raises(TypeError):
            app.wait_while_busy(time_out=5)  # type: ignore[call-arg]

    def test_text_range_compare(self) -> None:
        """``TextRange.compare(other=)``."""
        raw, other_raw = MagicMock(), MagicMock()
        raw.Compare.return_value = True
        assert TextRange(raw_text_range=raw).compare(other=TextRange(raw_text_range=other_raw)) is True

    def test_is_property_supported_direct(self) -> None:
        """``is_property_supported_direct(property_id=)``."""
        raw = MagicMock()
        AutomationElement(raw_element=raw).is_property_supported_direct(property_id="p")
        raw.IsPropertySupportedDirect.assert_called_with("p")

    def test_date_keywords(self) -> None:
        """``select_date``, ``add_to_selection``, ``cs_datetime`` and the picker setter take ``value``."""
        calendar = Calendar(raw_element=MagicMock())
        today = date(2024, 1, 2)
        calendar.select_date(value=today)
        calendar.add_to_selection(value=today)
        assert TypeCast.cs_datetime(value=today).Year == 2024
        picker = DateTimePicker(raw_element=MagicMock())
        picker.selected_date = today
        assert picker.raw_element.SelectedDate.Day == 2


class TestOtherRenames:
    """N-6, N-9, P-1, P-2, P-4, P-5, P-11, D-3."""

    def test_rectangle_intersect(self) -> None:
        """``Rectangle.intersect`` replaces the misspelt ``interset``."""
        first, second = Rectangle(raw_value=[0, 0, 10, 10]), Rectangle(raw_value=[5, 5, 10, 10])
        assert first.intersect(second) == Rectangle(raw_value=[5, 5, 5, 5])
        assert not hasattr(first, "interset")

    def test_automation_property_to_string_is_a_method(self) -> None:
        """``AutomationProperty.to_string`` is a method."""
        raw = MagicMock()
        raw.ToString.return_value = "text"
        assert AutomationProperty(raw_property=raw).to_string() == "text"

    def test_color_data_raw_value(self) -> None:
        """``ColorData`` stores its C# colour in ``raw_value``."""
        assert Color.Red.raw_value is not None
        assert ColorData(raw_value=Color.Red.raw_value).raw_value is Color.Red.raw_value

    def test_cache_request_holder(self) -> None:
        """``CacheRequest(raw_cache_request=)`` wraps an existing C# instance."""
        original = CacheRequest().raw_cache_request
        assert CacheRequest(raw_cache_request=original).raw_cache_request is original

    def test_application_calls_return_self(self) -> None:
        """``attach``/``attach_or_launch``/``launch_store_app`` return the application (P-11)."""
        app = Application()
        app.raw_application = MagicMock()
        assert app.attach(1) is app
        assert app.launch_store_app("id") is app
        assert app.attach_or_launch("x.exe") is app

    def test_application_factories(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """``attach_to`` returns a new :class:`Application` (P-4)."""
        raw_type = MagicMock()
        monkeypatch.setattr(Application, "raw_application", raw_type)
        assert isinstance(Application.attach_to(42), Application)
        raw_type.Attach.assert_called_once_with(42)

    def test_post_wait_on_click_variants(self) -> None:
        """``double_click``/``right_click``/``right_double_click`` accept ``post_wait`` (P-5)."""
        element = AutomationElement(raw_element=MagicMock())
        calls: list[str] = []
        element.double_click(post_wait=lambda: calls.append("d"))
        element.right_click(post_wait=lambda: calls.append("r"))
        element.right_double_click(post_wait=lambda: calls.append("rd"))
        assert calls == ["d", "r", "rd"]

    def test_video_recording_mode_removed(self) -> None:
        """``VideoRecordingMode`` is gone (D-3)."""
        import flaui.lib.config as config

        assert not hasattr(config, "VideoRecordingMode")
