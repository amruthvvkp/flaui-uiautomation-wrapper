"""Point at something on screen and see how to reach it from a test.

Run it, then move the mouse over the control within three seconds::

    uv run python examples/scripts/pick_point.py

It prints the element under the mouse and the parents around it, with the mouse position as a fraction of each
one's size. Pick the closest one that has an AutomationId or a stable name, and pass its two fractions
to ``point_in`` from ``examples/pytest/test_coordinates.py``.
"""

import time

# isort: off  -- the bridge must be initialised before any C#-backed import is used.
from flaui.lib.pythonnet_bridge import setup_pythonnet_bridge

setup_pythonnet_bridge()

from flaui.core.automation_base import AutomationBase
from flaui.core.input import Mouse
from flaui.lib.exceptions import FlaUIException
from flaui.lib.system.drawing import Point
from flaui.uia3 import UIA3Automation

# isort: on


def describe(automation: AutomationBase, point: Point) -> list[str]:
    """Describe the element at a point and each of its parents.

    :param automation: The automation to query.
    :param point: The screen point.
    :return: One line per element, innermost first.
    """
    lines, element = [], automation.from_point(point)
    while element is not None:
        box = element.bounding_rectangle
        if box.width and box.height and box.contains(point):
            across, down = (point.x - box.x) / box.width, (point.y - box.y) / box.height
            identifier = element.properties.automation_id.value_or_default
            lines.append(
                f"{element.control_type.name:<12} id={identifier!r} name={element.name!r} "
                f"across={across:.2f} down={down:.2f}"
            )
        try:
            element = element.parent
        except FlaUIException:  # the desktop has no parent
            break
    return lines


if __name__ == "__main__":
    print("Move the mouse over the control...")
    time.sleep(3)
    position = Mouse.position
    print(position)
    print("\n".join(describe(UIA3Automation(), position)))
