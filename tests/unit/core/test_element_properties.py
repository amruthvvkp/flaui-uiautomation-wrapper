"""Unit tests pinning C# properties that must stay Python properties (not methods).

``TitleBar.MinimizeButton``, ``Window.ModalWindows`` and ``Tab.SelectedTabItem`` are C# properties.
The wrappers used to call them like methods (``raw.MinimizeButton()``), which raised ``TypeError`` on
every use. A mock stands in for the C# element so these run without a UI.
"""

from unittest.mock import MagicMock

from flaui.core.automation_elements import Button, ComboBox, Tab, TabItem, TitleBar, Window
from flaui.lib.exceptions import ElementNotFound
import pytest


@pytest.mark.parametrize(
    ("attribute", "cs_property"),
    [
        ("minimize_button", "MinimizeButton"),
        ("maximize_button", "MaximizeButton"),
        ("restore_button", "RestoreButton"),
        ("close_button", "CloseButton"),
    ],
)
def test_title_bar_buttons_are_properties(attribute: str, cs_property: str) -> None:
    """Each title bar button is read from the C# property and wrapped as a Button."""
    raw = MagicMock()
    raw_button = MagicMock()
    setattr(raw, cs_property, raw_button)

    button = getattr(TitleBar(raw_element=raw), attribute)

    assert isinstance(button, Button)
    assert button.raw_element is raw_button


def test_modal_windows_is_a_property() -> None:
    """``modal_windows`` iterates the C# ``ModalWindows`` array and wraps each entry as a Window."""
    raw = MagicMock()
    raw.ModalWindows = [MagicMock(), MagicMock()]

    windows = Window(raw_element=raw).modal_windows

    assert [w.raw_element for w in windows] == raw.ModalWindows
    assert all(isinstance(w, Window) for w in windows)


def test_selected_tab_item_is_a_property() -> None:
    """``selected_tab_item`` wraps the C# ``SelectedTabItem`` property as a TabItem."""
    raw = MagicMock()

    item = Tab(raw_element=raw).selected_tab_item

    assert isinstance(item, TabItem)
    assert item.raw_element is raw.SelectedTabItem


def test_draw_highlight_passes_duration_as_int_milliseconds() -> None:
    """``draw_highlight`` must call ``OverlayManager.Show(Rectangle, Color, int ms)``, not a TimeSpan."""
    from flaui.core.automation_elements import AutomationElement
    from flaui.lib.system.drawing import Color

    raw = MagicMock()
    AutomationElement(raw_element=raw).draw_highlight(Color.Blue, duration=750)

    rect, color, duration = raw.Automation.OverlayManager.Show.call_args.args
    assert rect is raw.Properties.BoundingRectangle.Value
    assert duration == 750 and isinstance(duration, int)


@pytest.mark.parametrize(("item_count", "expected"), [(0, "reports no items"), (2, "it has 2 item")])
def test_combo_box_select_missing_index_raises_element_not_found(item_count: int, expected: str) -> None:
    """A C# index error becomes ``ElementNotFound`` and says whether the combo box has any items.

    :param item_count: Number of items the fake combo box exposes.
    :param expected: Text the error message must contain.
    """
    from System import IndexOutOfRangeException  # pyright: ignore

    raw = MagicMock()
    raw.Items = [MagicMock() for _ in range(item_count)]
    raw.Select.side_effect = IndexOutOfRangeException()

    with pytest.raises(ElementNotFound, match=expected):
        ComboBox(raw_element=raw).select(5)


def test_combo_box_select_missing_text_names_the_text() -> None:
    """A text with no match raises ``ElementNotFound`` naming the text."""
    raw = MagicMock()
    raw.Select.return_value = None

    with pytest.raises(ElementNotFound, match="'nope'"):
        ComboBox(raw_element=raw).select("nope")
