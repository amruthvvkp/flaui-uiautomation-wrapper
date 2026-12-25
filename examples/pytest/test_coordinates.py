"""Runnable recipes for "When an element can't be found" in the *Test design tips* guide.

Run it from the project root::

    uv run pytest examples/pytest/test_coordinates.py -v

Some applications draw their own controls, or give them no useful attributes. These recipes work out
where to click from an element that *can* be found, so no screen position is hard-coded.
"""

from flaui.core.automation_elements import AutomationElement, Window
from flaui.core.condition_factory import ConditionFactory
from flaui.lib.system.drawing import Point
from flaui.modules.automation import Automation
import pytest


# --8<-- [start:point_in]
def point_in(element: AutomationElement, across: float, down: float) -> Point:
    """Return a screen point inside an element, as fractions of its width and height.

    :param element: An element that can be found reliably.
    :param across: 0.0 is the left edge, 1.0 the right edge.
    :param down: 0.0 is the top edge, 1.0 the bottom edge.
    :return: The point, in screen coordinates.
    """
    box = element.bounding_rectangle  # read it now: the window may have moved
    return Point(box.x + box.width * across, box.y + box.height * down)


# --8<-- [end:point_in]


@pytest.fixture
def window_anchor(main_window: Window, condition_factory: ConditionFactory) -> AutomationElement:
    """Return the text box, standing in for the nearest element that can be found."""
    return main_window.find_first_descendant(condition_factory.by_automation_id("TextBox"))


def test_click_relative_to_an_anchor(window_anchor: AutomationElement) -> None:
    """Click a spot inside an element that can be found."""
    anchor = window_anchor
    # --8<-- [start:click]
    from flaui.core.input import Mouse

    Mouse.click(point_in(anchor, 0.9, 0.5), post_wait=True)  # near the right edge
    # --8<-- [end:click]
    assert anchor.properties.has_keyboard_focus.value


def test_check_before_clicking(automation: Automation, window_anchor: AutomationElement) -> None:
    """Ask UI Automation what is at a point before relying on it."""
    anchor = window_anchor
    # --8<-- [start:check]
    target = point_in(anchor, 0.9, 0.5)
    found = automation.automation_base.from_point(target)
    print(target, found.control_type, found.automation_id)
    # --8<-- [end:check]
    assert found.automation_id == "TextBox"


def test_locate_without_attributes(main_window: Window, condition_factory: ConditionFactory) -> None:
    """Find an element by its type and position among its neighbours."""
    window, cf = main_window, condition_factory
    # --8<-- [start:without_attributes]
    from flaui.core.definitions import ControlType

    boxes = window.find_all_descendants(cf.by_control_type(ControlType.CheckBox))
    topmost = min(boxes, key=lambda box: box.bounding_rectangle.top)
    # --8<-- [end:without_attributes]
    assert all(topmost.bounding_rectangle.top <= box.bounding_rectangle.top for box in boxes)
