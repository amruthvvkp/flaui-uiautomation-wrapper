"""Unit tests for the short constructors and the ``repr`` of ``Point``, ``Size`` and ``Rectangle``."""

from typing import Any, Callable

from flaui.lib.system.drawing import CSPoint, CSRectangle, Point, Rectangle, Size
import pytest

P, S, R = Point(1, 2), Size(3, 4), Rectangle(1, 2, 3, 4)


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (Point((1, 2)), P),
        (Point(x=1.4, y=1.6), P),
        (Point(CSPoint(1, 2)), P),
        (Point(P), P),
        (Point(raw_value=P), P),
        (Point(Size(1, 2)), P),
        (Size((3, 4)), S),
        (Size(width=3, height=4), S),
        (Size(Point(3, 4)), S),
        (Size(S), S),
        (Rectangle([1, 2, 3, 4]), R),
        (Rectangle(P, S), R),
        (Rectangle((P, S)), R),
        (Rectangle(x=1, y=2, width=3, height=4), R),
        (Rectangle(1.4, 1.6, 3, 4), R),
        (Rectangle(CSRectangle(1, 2, 3, 4)), R),
        (Rectangle(R), R),
    ],
)
def test_equivalent_forms(value: Any, expected: Any) -> None:
    """Every way of building the same value gives an equal object."""
    assert value == expected


def test_zero_and_negative_coordinates() -> None:
    """Zero is a coordinate, not a missing one, and monitors left of the main one are negative."""
    assert Point(0, 0).is_empty
    assert (Point(-5, 0).x, Point(-5, 0).y) == (-5, 0)


@pytest.mark.parametrize(
    "build",
    [
        lambda: Point(5),
        lambda: Point(1, 2, raw_value=(3, 4)),
        lambda: Point((1, 2), raw_value=(3, 4)),
        lambda: Size(1),
        lambda: Rectangle(1, 2),
        lambda: Rectangle(1, 2, 3),
    ],
)
def test_incomplete_or_conflicting_parts(build: Callable[[], Any]) -> None:
    """Half a coordinate, or two values at once, is an error."""
    with pytest.raises(ValueError, match="needs|not both"):
        build()


def test_repr_recreates_the_value() -> None:
    """``print(point)`` shows the coordinates in a form that can be pasted back."""
    assert (repr(P), str(S), repr(R)) == ("Point(1, 2)", "Size(3, 4)", "Rectangle(1, 2, 3, 4)")
