"""This module acts as a wrapper for classes listed in FlaUI.Core.Input namespace. It provides methods to interact with the keyboard and mouse."""

from enum import Enum
import time
from typing import Any, Callable, List, Optional, Tuple, Union

from FlaUI.Core.Input import (  # pyright: ignore
    Interpolation as CSInterpolation,
    Keyboard as CSKeyboard,
    Mouse as CSMouse,
    MouseButton as CSMouseButton,
    Touch as CSTouch,
    Wait as CSWait,
)

from flaui.core.automation_elements import AutomationElement
from flaui.core.windows_api import VirtualKeyShort
from flaui.lib.collections import TypeCast
from flaui.lib.exceptions import handle_csharp_exceptions
from flaui.lib.system.drawing import Point

#: Type of the optional ``post_wait`` argument: ``True`` waits 100 ms, a number waits that many
#: seconds, a callable is invoked, and ``None``/``False`` skips the wait.
PostWait = Optional[Union[bool, float, Callable[[], None]]]


class Wait:
    """Various helper tools used in various places, wrapper over Wait class in FlaUI.Core.Input namespace"""

    DEFAULT_TIMEOUT = 1  # in seconds

    @staticmethod
    def until_input_is_processed(timeout_in_secs: Optional[float] = None) -> None:
        """
        Waits a little to allow inputs (mouse, keyboard, ...) to be processed.

        :param timeout_in_secs: An optional timeout in **seconds**. If no value or None is passed, the timeout is 100ms.
        """
        wait_time = timeout_in_secs if timeout_in_secs is not None else 0.1  # default to 100ms
        time.sleep(wait_time)

    @staticmethod
    @handle_csharp_exceptions
    def until_responsive(automation_element: AutomationElement, timeout_in_secs: Optional[float] = None) -> bool:
        """Wait until the window that owns the element accepts input again.

        Mirrors C# ``Wait.UntilResponsive(AutomationElement, TimeSpan)``.

        :param automation_element: The element (usually a window) to wait for. A raw C# element works too.
        :param timeout_in_secs: How long to wait, in **seconds**, defaults to ``Wait.DEFAULT_TIMEOUT`` (1 s).
        :return: True if the element became responsive in time, False otherwise.
        """
        from System import TimeSpan  # pyright: ignore

        raw = getattr(automation_element, "raw_element", automation_element)
        seconds = timeout_in_secs if timeout_in_secs is not None else Wait.DEFAULT_TIMEOUT
        return bool(CSWait.UntilResponsive(raw, TimeSpan.FromSeconds(seconds)))

    @staticmethod
    @handle_csharp_exceptions
    def until_responsive_hwnd(hwnd: Any, timeout_in_secs: Optional[float] = None) -> bool:
        """Wait until the window with the given native handle accepts input again.

        Mirrors C# ``Wait.UntilResponsive(IntPtr, TimeSpan)``.

        :param hwnd: The window handle, as an ``int`` (e.g. ``app.main_window_handle``) or ``IntPtr``.
        :param timeout_in_secs: How long to wait, in **seconds**, defaults to ``Wait.DEFAULT_TIMEOUT`` (1 s).
        :return: True if the window became responsive in time, False otherwise.
        """
        from System import IntPtr, TimeSpan  # pyright: ignore

        handle = hwnd if isinstance(hwnd, IntPtr) else IntPtr(int(hwnd))
        seconds = timeout_in_secs if timeout_in_secs is not None else Wait.DEFAULT_TIMEOUT
        return bool(CSWait.UntilResponsive(handle, TimeSpan.FromSeconds(seconds)))

    @staticmethod
    def while_cursor_is_busy(timeout_in_secs: float = 30.0, poll_interval_secs: float = 0.1) -> bool:
        """Wait while the global mouse cursor shows a busy/loading state.

        Many large desktop applications show the *wait* (hourglass/spinner) or *app-starting* cursor
        while a new window loads its data. Calling this after navigating between screens avoids the
        sync issues that ``WaitWhileBusy`` / ``UntilResponsive`` miss, by polling the actual cursor
        the OS is showing until it returns to a non-busy shape (or the timeout elapses).

        Implemented in pure Python via Win32 ``GetCursorInfo`` (no C# dependency), per the project's
        preference for Python for non-core system utilities.

        :param timeout_in_secs: Maximum time to wait for the cursor to become idle.
        :param poll_interval_secs: How often to poll the cursor state, in seconds.
        :return: ``True`` if the cursor became idle within the timeout, ``False`` if it timed out
            while still busy. Also returns ``True`` when the cursor state cannot be read.
        """
        import ctypes
        from ctypes import wintypes

        class _POINT(ctypes.Structure):
            """Win32 ``POINT`` structure."""

            _fields_ = [("x", wintypes.LONG), ("y", wintypes.LONG)]

        class _CURSORINFO(ctypes.Structure):
            """Win32 ``CURSORINFO`` structure."""

            _fields_ = [
                ("cbSize", wintypes.DWORD),
                ("flags", wintypes.DWORD),
                ("hCursor", wintypes.HANDLE),
                ("ptScreenPos", _POINT),
            ]

        try:
            user32 = ctypes.windll.user32  # type: ignore[attr-defined]
        except (AttributeError, OSError):
            return True  # Not on Windows or no user32 — nothing to wait on.

        idc_wait, idc_appstarting = 32514, 32650  # IDC_WAIT, IDC_APPSTARTING
        busy_cursors = {user32.LoadCursorW(None, idc_wait), user32.LoadCursorW(None, idc_appstarting)}
        busy_cursors.discard(0)

        def _is_busy() -> bool:
            """Return whether the OS is currently showing a busy cursor."""
            info = _CURSORINFO()
            info.cbSize = ctypes.sizeof(_CURSORINFO)
            if not user32.GetCursorInfo(ctypes.byref(info)):
                return False  # Cannot read cursor state; treat as not busy.
            return info.hCursor in busy_cursors

        deadline = time.monotonic() + timeout_in_secs
        while _is_busy():
            if time.monotonic() >= deadline:
                return False
            time.sleep(poll_interval_secs)
        return True


class Keyboard:
    """Simulates Key input, wrapper over Keyboard class in FlaUI.Core.Input namespace"""

    @staticmethod
    @handle_csharp_exceptions
    def type(text: Union[str, List[VirtualKeyShort]]) -> None:
        """Types the given character.

        :param text: Text/Charecters/VirtualKeyShort key to enter
        """
        CSKeyboard.Type(text if isinstance(text, str) else [_.value for _ in text])

    @staticmethod
    @handle_csharp_exceptions
    def type_key(virtual_key: VirtualKeyShort) -> None:
        """Types a single virtual key (press and release).

        :param virtual_key: VirtualKeyShort key to type
        """
        CSKeyboard.Type(virtual_key.value)

    @staticmethod
    @handle_csharp_exceptions
    def type_simultaneously(text: List[VirtualKeyShort]) -> None:
        """Types the given keys simultaneously (starting with the first).

        :param text: VirtualKeyShort key to enter
        """
        CSKeyboard.TypeSimultaneously([_.value for _ in text])

    @staticmethod
    @handle_csharp_exceptions
    def type_scan_code(scan_code: int, is_extended_key: bool) -> None:
        """Types the given scan-code.

        :param scan_code: Scan code
        :param is_extended_key: Is Extended Key
        """
        CSKeyboard.TypeScanCode(scan_code, is_extended_key)

    @staticmethod
    @handle_csharp_exceptions
    def type_virtual_key_code(virtual_keycode: int) -> None:
        """Types the given virtual key-code.

        :param virtual_keycode: Virtual key-code
        """
        CSKeyboard.TypeVirtualKeyCode(virtual_keycode)

    @staticmethod
    @handle_csharp_exceptions
    def press(virtual_key: VirtualKeyShort) -> None:
        """Presses the given key.

        :param virtual_key: Virtual key
        """
        CSKeyboard.Press(virtual_key.value)

    @staticmethod
    @handle_csharp_exceptions
    def press_scan_code(scan_code: int, is_extended_key: bool) -> None:
        """Presses the given scan-code.

        :param scan_code: Scan code
        :param is_extended_key: Is Extended Key
        """
        CSKeyboard.PressScanCode(scan_code, is_extended_key)

    @staticmethod
    @handle_csharp_exceptions
    def press_virtual_key_code(virtual_keycode: int) -> None:
        """Presses the given virtual key-code.

        :param virtual_keycode: Virtual key-code
        """
        CSKeyboard.PressVirtualKeyCode(virtual_keycode)

    @staticmethod
    @handle_csharp_exceptions
    def release(virtual_key: VirtualKeyShort) -> None:
        """Releases the given key

        :param virtual_key: Virtual Key
        """
        CSKeyboard.Release(virtual_key.value)

    @staticmethod
    @handle_csharp_exceptions
    def release_scan_code(scan_code: int, is_extended_key: bool) -> None:
        """Releases the given scan-code.

        :param scan_code: Scan code
        :param is_extended_key: Is Extended Key
        """
        CSKeyboard.ReleaseScanCode(scan_code, is_extended_key)

    @staticmethod
    @handle_csharp_exceptions
    def release_virtual_key_code(virtual_keycode: int) -> None:
        """Releases the given virtual key-code.

        :param virtual_keycode: Virtual key-code
        """
        CSKeyboard.ReleaseVirtualKeyCode(virtual_keycode)

    @staticmethod
    @handle_csharp_exceptions
    def pressing(virtual_keys: List[VirtualKeyShort]) -> "PressedKeys":
        """Hold the given keys down until the returned handle is released.

        Use it as a context manager so the keys are released even if the block raises::

            with Keyboard.pressing([VirtualKeyShort.CONTROL]):
                Keyboard.type_key(VirtualKeyShort.KEY_A)  # Ctrl+A

        Mirrors C# ``Keyboard.Pressing``, which returns an ``IDisposable``.

        :param virtual_keys: Keys to hold down, pressed in order (released in reverse order).
        :return: A handle that releases the keys on ``release()`` or when the ``with`` block exits.
        """
        return PressedKeys(CSKeyboard.Pressing([_.value for _ in virtual_keys]))


class PressedKeys:
    """Keys held down by :meth:`Keyboard.pressing`; releases them on ``release()`` or ``with`` exit."""

    def __init__(self, cs_disposable: Any) -> None:
        """Wrap the C# disposable returned by ``Keyboard.Pressing``.

        :param cs_disposable: The C# ``IDisposable`` that releases the keys when disposed.
        """
        self.raw_disposable = cs_disposable
        self._released = False

    @handle_csharp_exceptions
    def release(self) -> None:
        """Release the held keys. Calling it again does nothing."""
        if not self._released:
            self._released = True
            self.raw_disposable.Dispose()

    def __enter__(self) -> "PressedKeys":
        """Return this handle; the keys are already held down."""
        return self

    def __exit__(self, *exc_info: Any) -> None:
        """Release the keys when the ``with`` block exits, even on error."""
        self.release()


class MouseButton(Enum):
    """Wrapper for MouseButton class in FlaUI.Core.Input C# namespace"""

    Left = CSMouseButton.Left  # The left mouse button
    Middle = CSMouseButton.Middle  # The middle mouse button
    Right = CSMouseButton.Right  # The right mouse button
    XButton1 = CSMouseButton.XButton1  # The fourth mouse button
    XButton2 = CSMouseButton.XButton2  # The fifth mouse button


class _MousePositionDescriptor:
    """Descriptor to make Mouse.position work as a class-level property."""

    def __get__(self, obj: Any, objtype: Any = None) -> Point:
        """Get the current mouse position as a Point object."""
        pos = CSMouse.Position
        return Point(raw_value=(pos.X, pos.Y))

    def __set__(self, obj: Any, value: Point) -> None:
        """Set the current mouse position from a Point object."""
        CSMouse.Position = value.raw_value


class _CSMouseSettingDescriptor:
    """Class-level descriptor that reads and writes a static ``FlaUI.Core.Input.Mouse`` setting.

    Assigning ``Mouse.move_pixels_per_millisecond = 2.0`` must reach the C# ``Mouse`` that performs the
    movement, so the value lives in C#, not in a Python class attribute.
    """

    def __init__(self, cs_name: str) -> None:
        """Bind the descriptor to a C# static property.

        :param cs_name: Name of the static property on the C# ``Mouse`` class.
        """
        self._cs_name = cs_name

    def __get__(self, obj: Any, objtype: Any = None) -> float:
        """Return the current C# value."""
        return float(getattr(CSMouse, self._cs_name))

    def __set__(self, obj: Any, value: float) -> None:
        """Set the C# value."""
        setattr(CSMouse, self._cs_name, float(value))


class _MouseMeta(type):
    """Metaclass so the mouse settings can be assigned on the class itself (``Mouse.x = ...``)."""

    move_pixels_per_millisecond = _CSMouseSettingDescriptor("MovePixelsPerMillisecond")
    move_pixels_per_step = _CSMouseSettingDescriptor("MovePixelsPerStep")


class Mouse(metaclass=_MouseMeta):
    """Mouse class to simulate mouse input, wrapper over Mouse class in FlaUI.Core.Input namespace

    Movement speed is controlled by two class-level settings that map straight onto FlaUI's C#
    ``Mouse``: ``Mouse.move_pixels_per_millisecond`` (default 0.5; higher is faster) and
    ``Mouse.move_pixels_per_step`` (default 10).
    """

    position = _MousePositionDescriptor()  # The current position of the mouse cursor

    @staticmethod
    @handle_csharp_exceptions
    def are_buttons_swapped() -> bool:
        """Flag to indicate if the buttons are swapped (left-handed)."""
        return CSMouse.AreButtonsSwapped

    @staticmethod
    def _apply_post_wait(post_wait: PostWait) -> None:
        """Applies post-wait logic after mouse operations."""
        if not post_wait:
            return
        if callable(post_wait):
            post_wait()
            return
        if post_wait is True:
            Wait.until_input_is_processed()
            return
        # bool is a subclass of int, so True must be handled before the numeric branch
        if isinstance(post_wait, (int, float)):
            Wait.until_input_is_processed(float(post_wait))
            return
        # any other truthy value falls back to the default wait
        Wait.until_input_is_processed()

    @staticmethod
    @handle_csharp_exceptions
    def move_by(
        delta_x: int,
        delta_y: int,
        post_wait: Optional[Union[bool, float, Callable[[], None]]] = None,
    ) -> None:
        """Moves the mouse by a given delta from the current position.

        :param delta_x: The delta for the x-axis
        :param delta_y: The delta for y-axis
        :param post_wait: Optional wait after operation. True=100ms, float=custom seconds, callable=custom function
        """
        CSMouse.MoveBy(delta_x, delta_y)
        Mouse._apply_post_wait(post_wait)

    @staticmethod
    @handle_csharp_exceptions
    def move_to(
        new_x: Optional[int] = None,
        new_y: Optional[int] = None,
        new_position: Optional[Point] = None,
        post_wait: Optional[Union[bool, float, Callable[[], None]]] = None,
    ) -> None:
        """Moves the mouse to a new position.

        :param new_x: The new position on x-axis
        :param new_y: The new position on y-axis
        :param new_position: The new position for the mouse.
        :param post_wait: Optional wait after operation. True=100ms, float=custom seconds, callable=custom function
        """
        if (new_x is not None and new_y is not None) or new_position is not None:
            if new_position is not None:
                CSMouse.MoveTo(new_position.raw_value)
            else:
                CSMouse.MoveTo(new_x, new_y)
        else:
            raise ValueError(
                "`new_x, new_y or new_position argument needs to be sent for the Mouse to move to a new position`"
            )
        Mouse._apply_post_wait(post_wait)

    @staticmethod
    @handle_csharp_exceptions
    def click(
        point: Optional[Point] = None,
        mouse_button: MouseButton = MouseButton.Left,
        post_wait: Optional[Union[bool, float, Callable[[], None]]] = None,
    ) -> None:
        """Clicks the specified mouse button at the current location.

        :param point:The position to move to before clicking.
        :param mouse_button: The mouse button to click. Defaults to the left button, defaults to MouseButton.Left
        :param post_wait: Optional wait after operation. True=100ms, float=custom seconds, callable=custom function
        """
        if point is None:
            CSMouse.Click(mouse_button.value)
        else:
            CSMouse.Click(point.raw_value, mouse_button.value)
        Mouse._apply_post_wait(post_wait)

    @staticmethod
    @handle_csharp_exceptions
    def double_click(
        point: Optional[Point] = None,
        mouse_button: MouseButton = MouseButton.Left,
        post_wait: Optional[Union[bool, float, Callable[[], None]]] = None,
    ) -> None:
        """Double-Clicks the specified mouse button at the current location.

        :param point:The position to move to before clicking.
        :param mouse_button: The mouse button to click. Defaults to the left button, defaults to MouseButton.Left
        :param post_wait: Optional wait after operation. True=100ms, float=custom seconds, callable=custom function
        """
        if point is None:
            CSMouse.DoubleClick(mouse_button.value)
        else:
            CSMouse.DoubleClick(point.raw_value, mouse_button.value)
        Mouse._apply_post_wait(post_wait)

    @staticmethod
    @handle_csharp_exceptions
    def down(
        mouse_button: MouseButton = MouseButton.Left,
        post_wait: Optional[Union[bool, float, Callable[[], None]]] = None,
    ) -> None:
        """Sends a mouse down command for the specified mouse button.

        :param mouse_button: The mouse button to press, defaults to MouseButton.Left
        :param post_wait: Optional wait after operation. True=100ms, float=custom seconds, callable=custom function
        """
        CSMouse.Down(mouse_button.value)
        Mouse._apply_post_wait(post_wait)

    @staticmethod
    @handle_csharp_exceptions
    def up(
        mouse_button: MouseButton = MouseButton.Left,
        post_wait: Optional[Union[bool, float, Callable[[], None]]] = None,
    ) -> None:
        """Sends a mouse up command for the specified mouse button.

        :param mouse_button: The mouse button to press, defaults to MouseButton.Left
        :param post_wait: Optional wait after operation. True=100ms, float=custom seconds, callable=custom function
        """
        CSMouse.Up(mouse_button.value)
        Mouse._apply_post_wait(post_wait)

    @staticmethod
    @handle_csharp_exceptions
    def scroll(lines: int, post_wait: Optional[Union[bool, float, Callable[[], None]]] = None) -> None:
        """Simulates scrolling of the mouse wheel up or down.

        :param lines: Lines to scroll
        :param post_wait: Optional wait after operation. True=100ms, float=custom seconds, callable=custom function
        """
        CSMouse.Scroll(lines)
        Mouse._apply_post_wait(post_wait)

    @staticmethod
    @handle_csharp_exceptions
    def horizontal_scroll(lines: int, post_wait: Optional[Union[bool, float, Callable[[], None]]] = None) -> None:
        """Simulates horizontal scrolling of the mouse wheel left or right.

        :param lines: Lines to scroll horizontally
        :param post_wait: Optional wait after operation. True=100ms, float=custom seconds, callable=custom function
        """
        CSMouse.HorizontalScroll(lines)
        Mouse._apply_post_wait(post_wait)

    @staticmethod
    @handle_csharp_exceptions
    def drag_horizontally(
        starting_point: Point,
        distance: int,
        mouse_button: MouseButton = MouseButton.Left,
        post_wait: Optional[Union[bool, float, Callable[[], None]]] = None,
    ) -> None:
        """Drags the mouse horizontally.

        :param starting_point: Starting point of the drag
        :param distance: The distance to drag, + for right, - for left
        :param mouse_button: The mouse button to use for dragging, defaults to MouseButton.Left
        :param post_wait: Optional wait after operation. True=100ms, float=custom seconds, callable=custom function
        """
        CSMouse.DragHorizontally(starting_point.raw_value, distance, mouse_button.value)
        Mouse._apply_post_wait(post_wait)

    @staticmethod
    @handle_csharp_exceptions
    def drag_vertically(
        starting_point: Point,
        distance: int,
        mouse_button: MouseButton = MouseButton.Left,
        post_wait: Optional[Union[bool, float, Callable[[], None]]] = None,
    ) -> None:
        """Drags the mouse vertically.

        :param starting_point: Starting point of the drag
        :param distance: The distance to drag, + for right, - for left
        :param mouse_button: The mouse button to use for dragging, defaults to MouseButton.Left
        :param post_wait: Optional wait after operation. True=100ms, float=custom seconds, callable=custom function
        """
        CSMouse.DragVertically(starting_point.raw_value, distance, mouse_button.value)
        Mouse._apply_post_wait(post_wait)

    @staticmethod
    @handle_csharp_exceptions
    def drag(
        starting_point: Point,
        ending_point: Optional[Point] = None,
        distance_x: Optional[int] = None,
        distance_y: Optional[int] = None,
        mouse_button: MouseButton = MouseButton.Left,
        post_wait: Optional[Union[bool, float, Callable[[], None]]] = None,
    ) -> None:
        """Drags the mouse from starting point to ending point or by distance.

        :param starting_point: Starting point of the drag
        :param ending_point: Ending point of the drag (if using point-to-point drag)
        :param distance_x: The x distance to drag, + for right, - for left
        :param distance_y: The y distance to drag, + for right, - for left
        :param mouse_button: The mouse button to use for dragging, defaults to MouseButton.Left
        :param post_wait: Optional wait after operation. True=100ms, float=custom seconds, callable=custom function
        """
        if ending_point is not None:
            CSMouse.Drag(starting_point.raw_value, ending_point.raw_value, mouse_button.value)
        elif distance_x is not None and distance_y is not None:
            CSMouse.Drag(starting_point.raw_value, distance_x, distance_y, mouse_button.value)
        else:
            raise ValueError("`ending_point or (distance_x and distance_y) must be provided to drag the mouse.")
        Mouse._apply_post_wait(post_wait)

    @staticmethod
    @handle_csharp_exceptions
    def left_click(point: Optional[Point], post_wait: Optional[Union[bool, float, Callable[[], None]]] = None) -> None:
        """Performs a left click.

        :param point: The position to move before clicking.
        :param post_wait: Optional wait after operation. True=100ms, float=custom seconds, callable=custom function
        """
        if point is None:
            CSMouse.LeftClick()
        else:
            CSMouse.LeftClick(point.raw_value)
        Mouse._apply_post_wait(post_wait)

    @staticmethod
    @handle_csharp_exceptions
    def left_double_click(
        point: Optional[Point], post_wait: Optional[Union[bool, float, Callable[[], None]]] = None
    ) -> None:
        """Performs a left double click.

        :param point: The position to move before clicking.
        :param post_wait: Optional wait after operation. True=100ms, float=custom seconds, callable=custom function
        """
        if point is None:
            CSMouse.LeftDoubleClick()
        else:
            CSMouse.LeftDoubleClick(point.raw_value)
        Mouse._apply_post_wait(post_wait)

    @staticmethod
    @handle_csharp_exceptions
    def right_click(point: Optional[Point], post_wait: Optional[Union[bool, float, Callable[[], None]]] = None) -> None:
        """Performs a right click.

        :param point: The position to move before clicking.
        :param post_wait: Optional wait after operation. True=100ms, float=custom seconds, callable=custom function
        """
        if point is None:
            CSMouse.RightClick()
        else:
            CSMouse.RightClick(point.raw_value)
        Mouse._apply_post_wait(post_wait)

    @staticmethod
    @handle_csharp_exceptions
    def right_double_click(
        point: Optional[Point], post_wait: Optional[Union[bool, float, Callable[[], None]]] = None
    ) -> None:
        """Performs a right double click.

        :param point: The position to move before clicking.
        :param post_wait: Optional wait after operation. True=100ms, float=custom seconds, callable=custom function
        """
        if point is None:
            CSMouse.RightDoubleClick()
        else:
            CSMouse.RightDoubleClick(point.raw_value)
        Mouse._apply_post_wait(post_wait)


def apply_post_wait(post_wait: PostWait) -> None:
    """Apply a ``post_wait`` value after an input operation.

    Public counterpart of the private ``Mouse._apply_post_wait``, for use outside this module.

    :param post_wait: ``True`` waits 100 ms, a number waits that many seconds, a callable is invoked,
        and ``None``/``False`` does nothing.
    """
    Mouse._apply_post_wait(post_wait)  # pylint: disable=protected-access


class Interpolation:
    """Interpolation tool to transition points during a time frame, wrapper over Interpolation class in FlaUI.Core.Input namespace"""

    @staticmethod
    @handle_csharp_exceptions
    def execute(
        action: Callable[[List[Point]], None],
        start_end_points: List[Tuple[Point, Point]],
        duration_ms: int,
        interval_ms: int = 10,
        skip_initial_position: bool = False,
    ) -> None:
        """Transitions the given points from start to end in the given duration.

        :param action: The action (callable) to execute for each interval with Point[] argument
        :param start_end_points: A list of tuples with start/end points
        :param duration_ms: The total duration for the transition in milliseconds
        :param interval_ms: The interval of each step in milliseconds, defaults to 10
        :param skip_initial_position: Skip firing action for initial position, defaults to False
        """
        from System import (  # pyright: ignore
            Action as CSAction,  # pyright: ignore
            Array,
            Tuple as CSTuple,
        )
        from System.Drawing import Point as CSPoint  # pyright: ignore

        # Convert Python action to C# Action<Point[]>
        def cs_action_wrapper(points: Any) -> None:
            """Wrapper to convert C# Point[] to Python Point list and call the Python action."""
            # Convert C# Point[] to Python Point list
            py_points = [Point(raw_value=p) for p in points]
            action(py_points)

        cs_action = CSAction[Array[CSPoint]](cs_action_wrapper)

        # Convert start/end points to C# Tuple<Point, Point>[]
        cs_tuples = [CSTuple.Create(p[0].raw_value, p[1].raw_value) for p in start_end_points]
        cs_array = Array[CSTuple[CSPoint, CSPoint]](cs_tuples)

        CSInterpolation.Execute(
            cs_action,
            cs_array,
            TypeCast.cs_timespan(duration_ms),
            TypeCast.cs_timespan(interval_ms),
            skip_initial_position,
        )

    @staticmethod
    @handle_csharp_exceptions
    def execute_single(
        action: Callable[[Point], None],
        start_point: Point,
        end_point: Point,
        duration_ms: int,
        interval_ms: int = 10,
        skip_initial_position: bool = False,
    ) -> None:
        """Transitions a single point from start to end in the given duration.

        :param action: The action (callable) to execute for each interval with Point argument
        :param start_point: The starting point
        :param end_point: The end point
        :param duration_ms: The total duration for the transition in milliseconds
        :param interval_ms: The interval of each step in milliseconds, defaults to 10
        :param skip_initial_position: Skip firing action for initial position, defaults to False
        """
        from System import Action as CSAction  # pyright: ignore
        from System.Drawing import Point as CSPoint  # pyright: ignore

        # Convert Python action to C# Action<Point>
        def cs_action_wrapper(point: Any) -> None:
            """Wrapper to convert C# Point to Python Point and call the Python action."""
            action(Point(raw_value=point))

        cs_action = CSAction[CSPoint](cs_action_wrapper)

        CSInterpolation.Execute(
            cs_action,
            start_point.raw_value,
            end_point.raw_value,
            TypeCast.cs_timespan(duration_ms),
            TypeCast.cs_timespan(interval_ms),
            skip_initial_position,
        )

    @staticmethod
    @handle_csharp_exceptions
    def execute_rotation(
        action: Callable[[Point], None],
        center_point: Point,
        radius: float,
        start_angle: float,
        end_angle: float,
        duration_ms: int,
        interval_ms: int = 10,
        skip_initial_position: bool = False,
    ) -> None:
        """Performs a rotation transition around the given point.

        :param action: The action (callable) to execute for each interval with Point argument
        :param center_point: The center point of the rotation
        :param radius: The radius of the rotation
        :param start_angle: The starting angle (in radians)
        :param end_angle: The ending angle (in radians)
        :param duration_ms: The total duration for the transition in milliseconds
        :param interval_ms: The interval of each step in milliseconds, defaults to 10
        :param skip_initial_position: Skip firing action for initial position, defaults to False
        """
        from System import Action as CSAction  # pyright: ignore
        from System.Drawing import Point as CSPoint  # pyright: ignore

        # Convert Python action to C# Action<Point>
        def cs_action_wrapper(point: Any) -> None:
            """Wrapper to convert C# Point to Python Point and call the Python action."""
            action(Point(raw_value=point))

        cs_action = CSAction[CSPoint](cs_action_wrapper)

        CSInterpolation.ExecuteRotation(
            cs_action,
            center_point.raw_value,
            radius,
            start_angle,
            end_angle,
            TypeCast.cs_timespan(duration_ms),
            TypeCast.cs_timespan(interval_ms),
            skip_initial_position,
        )


class Touch:
    """Touch class to simulate touch input, wrapper over Touch class in FlaUI.Core.Input namespace"""

    @staticmethod
    @handle_csharp_exceptions
    def tap(points: Optional[List[Point]] = None) -> None:
        """Performs a tap on the given point or points.

        :param points: Point to touch, defaults to None
        """
        if points is None:
            CSTouch.Tap()
        else:
            CSTouch.Tap([_.raw_value for _ in points])

    @staticmethod
    @handle_csharp_exceptions
    def hold(duration: int, points: Optional[List[Point]] = None) -> None:
        """Performs a hold on the given point or points.

        :param duration: The duration of the hold in milliseconds
        :param points: Point to touch, defaults to None
        """
        CSTouch.Hold(TypeCast.cs_timespan(duration), [_.raw_value for _ in points] if points else None)

    @staticmethod
    @handle_csharp_exceptions
    def pinch(center: Point, start_radius: int, end_radius: int, duration: int, angle: int = 45) -> None:
        """Performs a pinch with two fingers.

        :param center: The center point of the pinch.
        :param start_radius: The starting radius.
        :param end_radius: The end radius.
        :param duration: The duration of the action.
        :param angle: The angle of the two points, relative to the x-axis, defaults to 45
        """
        CSTouch.Pinch(center.raw_value, start_radius, end_radius, TypeCast.cs_timespan(duration), angle)

    @staticmethod
    @handle_csharp_exceptions
    def transition(duration: int, start_end_points: Tuple[Point, Point]) -> None:
        """Transitions all the points from the start point to the end points.

        :param duration: The duration for the action.
        :param start_end_points: The list of start/end point tuples.
        """
        CSTouch.Transition(TypeCast.cs_timespan(duration), [_.raw_value for _ in start_end_points])

    @staticmethod
    @handle_csharp_exceptions
    def drag(duration: int, start_point: Point, end_point: Point) -> None:
        """Performs a touch-drag from the start point to the end point.

        :param duration: The duration of the action.
        :param start_point: The starting point of the drag.
        :param end_point: The end point of the drag.
        """
        CSTouch.Drag(TypeCast.cs_timespan(duration), start_point.raw_value, end_point.raw_value)

    @staticmethod
    @handle_csharp_exceptions
    def rotate(center: Point, radius: int, start_angle: int, end_angle: int, duration: int) -> None:
        """Performs a 2-finger rotation around the given point where the first finger is at the center and the second is rotated around.

        :param center: The center point of the rotation.
        :param radius: The radius of the rotation.
        :param start_angle: The starting angle (in rad).
        :param end_angle: The ending angle (in rad).
        :param duration: The total duration for the transition.
        """
        CSTouch.Rotate(center.raw_value, radius, start_angle, end_angle, TypeCast.cs_timespan(duration))
