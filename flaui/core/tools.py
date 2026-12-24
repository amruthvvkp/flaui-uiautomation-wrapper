"""
This module contains classes and methods for retrying actions.
Although the retry methods are not used in the library, they are still useful for the end user.
FlaUI.Core.Tools do have some useful methods for retrying actions, but translations between Python and C# for these classes has been quite complex.
These custom retry methods are written in Python and can be used directly in the library.
These can be actively used during test automation for reliability and improved performance.
"""

from collections.abc import Iterable
import time
from typing import TYPE_CHECKING, Any, Callable, Optional, TypeVar, Union

import psutil

from flaui.lib.exceptions import handle_csharp_exceptions

if TYPE_CHECKING:
    from flaui.core.automation_elements import AutomationElement
    from flaui.core.windows_api import AccessibilityRole, AccessibilityState

T = TypeVar("T")


class Retry:
    """Polling helpers modelled on C# ``FlaUI.Core.Tools.Retry``.

    Every method calls ``retry_method`` repeatedly until its condition holds or ``timeout`` runs out.
    Unlike C#, ``timeout`` and ``interval`` are plain integers in **milliseconds** (not ``TimeSpan``),
    and results are returned directly (not wrapped in a ``RetryResult``).

    Pick the method by what you are waiting for:

    - a value to become truthy: :meth:`while_` (returns it) or :meth:`while_false` (returns ``bool``)
    - a value to become falsy: :meth:`while_not` or :meth:`while_true`
    - a non-None value: :meth:`while_null`; a value to go away (become None): :meth:`while_not_null`
    - a non-empty collection: :meth:`while_empty`
    - a call to stop raising (e.g. lookups raising ``ElementNotFound``): :meth:`while_exception`
    """

    @staticmethod
    def _now_ms() -> float:
        """Get the current time in milliseconds."""
        return time.monotonic() * 1000.0

    @staticmethod
    def _sleep_ms(ms: int) -> None:
        """Sleep for the specified number of milliseconds."""
        time.sleep(ms / 1000.0)

    @staticmethod
    def while_(
        retry_method: Callable[[], T],
        timeout: int = 1000,
        interval: int = 100,
        throw_on_timeout: bool = False,
        ignore_exception: bool = False,
        timeout_message: Optional[str] = None,
        last_value_on_timeout: bool = False,
        default_on_timeout: Optional[T] = None,
    ) -> T:
        """Retry until ``retry_method`` returns a truthy value, and return that value.

        Mirrors the polling of C# ``Retry.While``. Unlike C#, there is no separate check function:
        the result itself is tested for truthiness.

        Only ``ValueError`` and ``AssertionError`` are handled (see ``ignore_exception``). Any other
        exception, including :class:`~flaui.lib.exceptions.ElementNotFound`, propagates straight away;
        use :meth:`while_exception` to retry a lookup that raises until it succeeds.

        Example::

            value = Retry.while_(lambda: label.text, timeout=5000, interval=100)  # 5 s

        :param retry_method: Callable taking no arguments; it is called repeatedly.
        :param timeout: How long to keep retrying, in **milliseconds**, defaults to 1000.
        :param interval: Pause between attempts, in **milliseconds**, defaults to 100.
        :param throw_on_timeout: Raise ``TimeoutError`` when the timeout is reached, defaults to False.
        :param ignore_exception: Treat a ``ValueError`` / ``AssertionError`` from ``retry_method`` as a
            failed attempt and keep retrying, instead of re-raising it, defaults to False.
        :param timeout_message: Message for the ``TimeoutError``, defaults to None.
        :param last_value_on_timeout: On timeout, return the last (falsy) result instead of raising,
            defaults to False.
        :param default_on_timeout: On timeout, return this value instead of raising, defaults to None.
        :raises TimeoutError: On timeout, unless ``last_value_on_timeout`` or ``default_on_timeout``
            provides a value to return.
        :return: The first truthy result.
        """
        start = Retry._now_ms()
        last_value: Optional[T] = None
        while True:
            try:
                val = retry_method()
                last_value = val
                if val:
                    return val
            except (ValueError, AssertionError) as e:
                if not ignore_exception:
                    raise
                last_value = e  # type: ignore
            if Retry._now_ms() - start >= timeout:
                if throw_on_timeout:
                    raise TimeoutError(timeout_message or f"Timeout of {timeout} ms exceeded.")
                if last_value_on_timeout:
                    return last_value  # type: ignore
                if default_on_timeout is not None:
                    return default_on_timeout
                raise TimeoutError(timeout_message or f"Timeout of {timeout} ms exceeded.")
            Retry._sleep_ms(interval)

    @staticmethod
    def while_not(
        retry_method: Callable[[], T],
        timeout: int = 1000,
        interval: int = 100,
        throw_on_timeout: bool = False,
        ignore_exception: bool = False,
        timeout_message: Optional[str] = None,
        last_value_on_timeout: bool = False,
        default_on_timeout: Optional[T] = None,
    ) -> T:
        """Retry until ``retry_method`` returns a falsy value, and return that value.

        Only ``ValueError`` and ``AssertionError`` are handled (see ``ignore_exception``). Any other
        exception, including :class:`~flaui.lib.exceptions.ElementNotFound`, propagates straight away;
        use :meth:`while_exception` to retry a lookup that raises until it succeeds.

        :param retry_method: Callable taking no arguments; it is called repeatedly.
        :param timeout: How long to keep retrying, in **milliseconds**, defaults to 1000.
        :param interval: Pause between attempts, in **milliseconds**, defaults to 100.
        :param throw_on_timeout: Raise ``TimeoutError`` when the timeout is reached, defaults to False.
        :param ignore_exception: Treat a ``ValueError`` / ``AssertionError`` from ``retry_method`` as a
            failed attempt and keep retrying, instead of re-raising it, defaults to False.
        :param timeout_message: Message for the ``TimeoutError``, defaults to None.
        :param last_value_on_timeout: On timeout, return the last (truthy) result instead of raising,
            defaults to False.
        :param default_on_timeout: On timeout, return this value instead of raising, defaults to None.
        :raises TimeoutError: On timeout, unless ``last_value_on_timeout`` or ``default_on_timeout``
            provides a value to return.
        :return: The first falsy result.
        """
        start = Retry._now_ms()
        last_value: Optional[T] = None
        while True:
            try:
                val = retry_method()
                last_value = val
                if not val:
                    return val
            except (ValueError, AssertionError) as e:
                if not ignore_exception:
                    raise
                last_value = e  # type: ignore
            if Retry._now_ms() - start >= timeout:
                if throw_on_timeout:
                    raise TimeoutError(timeout_message or f"Timeout of {timeout} ms exceeded.")
                if last_value_on_timeout:
                    return last_value  # type: ignore
                if default_on_timeout is not None:
                    return default_on_timeout
                raise TimeoutError(timeout_message or f"Timeout of {timeout} ms exceeded.")
            Retry._sleep_ms(interval)

    @staticmethod
    def while_true(  # pylint: disable=unused-argument  # last_value/default_on_timeout: C# signature parity
        retry_method: Callable[[], T],
        timeout: int = 1000,
        interval: int = 100,
        throw_on_timeout: bool = False,
        ignore_exception: bool = False,
        timeout_message: Optional[str] = None,
        last_value_on_timeout: bool = False,
        default_on_timeout: Optional[T] = None,
    ) -> bool:
        """Retry while ``retry_method`` returns a truthy value; succeed once it becomes falsy.

        Python equivalent of C# ``Retry.WhileTrue``, which returns a ``RetryResult<bool>``; this
        returns the boolean directly.

        Only ``ValueError`` and ``AssertionError`` are handled (see ``ignore_exception``). Any other
        exception, including :class:`~flaui.lib.exceptions.ElementNotFound`, propagates straight away;
        use :meth:`while_exception` to retry a lookup that raises until it succeeds.

        :param retry_method: Callable taking no arguments; it is called repeatedly.
        :param timeout: How long to keep retrying, in **milliseconds**, defaults to 1000.
        :param interval: Pause between attempts, in **milliseconds**, defaults to 100.
        :param throw_on_timeout: Raise ``TimeoutError`` when the timeout is reached, defaults to False.
        :param ignore_exception: Treat a ``ValueError`` / ``AssertionError`` from ``retry_method`` as a
            failed attempt and keep retrying, instead of re-raising it, defaults to False.
        :param timeout_message: Message for the ``TimeoutError``, defaults to None.
        :param last_value_on_timeout: Accepted for signature parity; not used.
        :param default_on_timeout: Accepted for signature parity; not used.
        :raises TimeoutError: On timeout, only when ``throw_on_timeout`` is True.
        :return: True if the predicate became falsy in time, False if the timeout was reached.
        """
        start = Retry._now_ms()
        while True:
            try:
                if not bool(retry_method()):
                    return True
            except (ValueError, AssertionError):
                if not ignore_exception:
                    raise
            if Retry._now_ms() - start >= timeout:
                if throw_on_timeout:
                    raise TimeoutError(timeout_message or f"Timeout of {timeout} ms exceeded.")
                return False
            Retry._sleep_ms(interval)

    @staticmethod
    def while_false(  # pylint: disable=unused-argument  # last_value/default_on_timeout: C# signature parity
        retry_method: Callable[[], T],
        timeout: int = 1000,
        interval: int = 100,
        throw_on_timeout: bool = False,
        ignore_exception: bool = False,
        timeout_message: Optional[str] = None,
        last_value_on_timeout: bool = False,
        default_on_timeout: Optional[T] = None,
    ) -> bool:
        """Retry while ``retry_method`` returns a falsy value; succeed once it becomes truthy.

        This is the usual "wait until" helper::

            Retry.while_false(lambda: button.is_enabled, timeout=2000)

        Python equivalent of C# ``Retry.WhileFalse``, which returns a ``RetryResult<bool>``; this
        returns the boolean directly.

        Only ``ValueError`` and ``AssertionError`` are handled (see ``ignore_exception``). Any other
        exception, including :class:`~flaui.lib.exceptions.ElementNotFound`, propagates straight away;
        use :meth:`while_exception` to retry a lookup that raises until it succeeds.

        :param retry_method: Callable taking no arguments; it is called repeatedly.
        :param timeout: How long to keep retrying, in **milliseconds**, defaults to 1000.
        :param interval: Pause between attempts, in **milliseconds**, defaults to 100.
        :param throw_on_timeout: Raise ``TimeoutError`` when the timeout is reached, defaults to False.
        :param ignore_exception: Treat a ``ValueError`` / ``AssertionError`` from ``retry_method`` as a
            failed attempt and keep retrying, instead of re-raising it, defaults to False.
        :param timeout_message: Message for the ``TimeoutError``, defaults to None.
        :param last_value_on_timeout: Accepted for signature parity; not used.
        :param default_on_timeout: Accepted for signature parity; not used.
        :raises TimeoutError: On timeout, only when ``throw_on_timeout`` is True.
        :return: True if the predicate became truthy in time, False if the timeout was reached.
        """
        start = Retry._now_ms()
        while True:
            try:
                if bool(retry_method()):
                    return True
            except (ValueError, AssertionError):
                if not ignore_exception:
                    raise
            if Retry._now_ms() - start >= timeout:
                if throw_on_timeout:
                    raise TimeoutError(timeout_message or f"Timeout of {timeout} ms exceeded.")
                return False
            Retry._sleep_ms(interval)

    @staticmethod
    def while_null(  # pylint: disable=unused-argument  # last_value/default_on_timeout: C# signature parity
        retry_method: Callable[[], T],
        timeout: int = 1000,
        interval: int = 100,
        throw_on_timeout: bool = False,
        ignore_exception: bool = False,
        timeout_message: Optional[str] = None,
        last_value_on_timeout: bool = False,
        default_on_timeout: Optional[T] = None,
    ) -> T:
        """Retry while ``retry_method`` returns None, and return the first non-None result.

        Only ``ValueError`` and ``AssertionError`` are handled (see ``ignore_exception``). Any other
        exception, including :class:`~flaui.lib.exceptions.ElementNotFound`, propagates straight away;
        use :meth:`while_exception` to retry a lookup that raises until it succeeds.

        :param retry_method: Callable taking no arguments; it is called repeatedly.
        :param timeout: How long to keep retrying, in **milliseconds**, defaults to 1000.
        :param interval: Pause between attempts, in **milliseconds**, defaults to 100.
        :param throw_on_timeout: Raise ``TimeoutError`` when the timeout is reached, defaults to False.
        :param ignore_exception: Treat a ``ValueError`` / ``AssertionError`` from ``retry_method`` as a
            failed attempt and keep retrying, instead of re-raising it, defaults to False.
        :param timeout_message: Message for the ``TimeoutError``, defaults to None.
        :param last_value_on_timeout: Accepted for signature parity; not used.
        :param default_on_timeout: Accepted for signature parity; not used.
        :raises TimeoutError: On timeout, only when ``throw_on_timeout`` is True.
        :return: The first non-None result, or None if the timeout was reached.
        """
        start = Retry._now_ms()
        while True:
            try:
                val = retry_method()
                if val is not None:
                    return val
            except (ValueError, AssertionError):
                if not ignore_exception:
                    raise
            if Retry._now_ms() - start >= timeout:
                if throw_on_timeout:
                    raise TimeoutError(timeout_message or f"Timeout of {timeout} ms exceeded.")
                return None  # type: ignore
            Retry._sleep_ms(interval)

    @staticmethod
    def while_not_null(  # pylint: disable=unused-argument  # last_value/default_on_timeout: C# signature parity
        retry_method: Callable[[], T],
        timeout: int = 1000,
        interval: int = 100,
        throw_on_timeout: bool = False,
        ignore_exception: bool = False,
        timeout_message: Optional[str] = None,
        last_value_on_timeout: bool = False,
        default_on_timeout: Optional[T] = None,
    ) -> T:
        """Retry while ``retry_method`` returns a non-None value; succeed once it returns None.

        Useful for waiting until something disappears.

        Only ``ValueError`` and ``AssertionError`` are handled (see ``ignore_exception``). Any other
        exception, including :class:`~flaui.lib.exceptions.ElementNotFound`, propagates straight away;
        use :meth:`while_exception` to retry a lookup that raises until it succeeds.

        :param retry_method: Callable taking no arguments; it is called repeatedly.
        :param timeout: How long to keep retrying, in **milliseconds**, defaults to 1000.
        :param interval: Pause between attempts, in **milliseconds**, defaults to 100.
        :param throw_on_timeout: Raise ``TimeoutError`` when the timeout is reached, defaults to False.
        :param ignore_exception: Treat a ``ValueError`` / ``AssertionError`` from ``retry_method`` as a
            failed attempt and keep retrying, instead of re-raising it, defaults to False.
        :param timeout_message: Message for the ``TimeoutError``, defaults to None.
        :param last_value_on_timeout: Accepted for signature parity; the last value is always returned
            on timeout.
        :param default_on_timeout: Accepted for signature parity; not used.
        :raises TimeoutError: On timeout, only when ``throw_on_timeout`` is True.
        :return: None once the result became None, or the last result if the timeout was reached.
        """
        start = Retry._now_ms()
        last_value: Optional[T] = None
        while True:
            try:
                val = retry_method()
                last_value = val
                if val is None:
                    return None  # type: ignore
            except (ValueError, AssertionError) as e:
                if not ignore_exception:
                    raise
                last_value = e  # type: ignore
            if Retry._now_ms() - start >= timeout:
                if throw_on_timeout:
                    raise TimeoutError(timeout_message or f"Timeout of {timeout} ms exceeded.")
                return last_value  # type: ignore
            Retry._sleep_ms(interval)

    @staticmethod
    def while_empty(
        retry_method: Callable[[], T],
        timeout: int = 1000,
        interval: int = 100,
        throw_on_timeout: bool = False,
        ignore_exception: bool = False,
        timeout_message: Optional[str] = None,
        last_value_on_timeout: bool = False,
        default_on_timeout: Optional[T] = None,
    ) -> T:
        """Retry while ``retry_method`` returns an empty iterable, and return the first non-empty result.

        A non-iterable result counts as "not empty" and is returned straight away.

        Only ``ValueError`` and ``AssertionError`` are handled (see ``ignore_exception``). Any other
        exception, including :class:`~flaui.lib.exceptions.ElementNotFound`, propagates straight away;
        use :meth:`while_exception` to retry a lookup that raises until it succeeds.

        :param retry_method: Callable taking no arguments; it is called repeatedly.
        :param timeout: How long to keep retrying, in **milliseconds**, defaults to 1000.
        :param interval: Pause between attempts, in **milliseconds**, defaults to 100.
        :param throw_on_timeout: Raise ``TimeoutError`` when the timeout is reached, defaults to False.
        :param ignore_exception: Treat a ``ValueError`` / ``AssertionError`` from ``retry_method`` as a
            failed attempt and keep retrying, instead of re-raising it, defaults to False.
        :param timeout_message: Message for the ``TimeoutError``, defaults to None.
        :param last_value_on_timeout: On timeout, return the last (empty) result instead of raising,
            defaults to False.
        :param default_on_timeout: On timeout, return this value instead of raising, defaults to None.
        :raises TimeoutError: On timeout, unless ``last_value_on_timeout`` or ``default_on_timeout``
            provides a value to return.
        :return: The first non-empty result.
        """
        start = Retry._now_ms()
        last_value: Optional[T] = None
        while True:
            try:
                val = retry_method()
                last_value = val
                if not (isinstance(val, Iterable) and not val):
                    return val
            except (ValueError, AssertionError) as e:
                if not ignore_exception:
                    raise
                last_value = e  # type: ignore
            if Retry._now_ms() - start >= timeout:
                if throw_on_timeout:
                    raise TimeoutError(timeout_message or f"Timeout of {timeout} ms exceeded.")
                if last_value_on_timeout:
                    return last_value  # type: ignore
                if default_on_timeout is not None:
                    return default_on_timeout
                raise TimeoutError(timeout_message or f"Timeout of {timeout} ms exceeded.")
            Retry._sleep_ms(interval)

    @staticmethod
    def while_exception(  # pylint: disable=unused-argument  # last_value/default_on_timeout: C# signature parity
        retry_method: Callable[[], T],
        timeout: int = 1000,
        interval: int = 100,
        throw_on_timeout: bool = False,
        ignore_exception: bool = False,
        timeout_message: Optional[str] = None,
        last_value_on_timeout: bool = False,
        default_on_timeout: Optional[T] = None,
    ) -> T:
        """Retry while ``retry_method`` raises any exception, and return its first successful result.

        This is the helper for element lookups, which raise
        :class:`~flaui.lib.exceptions.ElementNotFound` until the element exists::

            button = Retry.while_exception(
                lambda: window.find_first_descendant(cf.by_automation_id("OK")),
                timeout=5000,
                throw_on_timeout=True,
            )

        :param retry_method: Callable taking no arguments; it is called repeatedly.
        :param timeout: How long to keep retrying, in **milliseconds**, defaults to 1000.
        :param interval: Pause between attempts, in **milliseconds**, defaults to 100.
        :param throw_on_timeout: On timeout, raise ``TimeoutError`` instead of re-raising the last
            exception, defaults to False.
        :param ignore_exception: On timeout, raise ``TimeoutError`` instead of re-raising the last
            exception, defaults to False.
        :param timeout_message: Message for the ``TimeoutError``, defaults to None.
        :param last_value_on_timeout: Accepted for signature parity; not used.
        :param default_on_timeout: Accepted for signature parity; not used.
        :raises TimeoutError: On timeout, when ``throw_on_timeout`` or ``ignore_exception`` is True.
        :raises Exception: On timeout otherwise: the last exception ``retry_method`` raised.
        :return: The first result returned without raising.
        """
        start = Retry._now_ms()
        last_exc: Optional[Exception] = None
        while True:
            try:
                return retry_method()
            except Exception as e:  # Always ignore and retry until success
                last_exc = e
            if Retry._now_ms() - start >= timeout:
                if throw_on_timeout:
                    raise TimeoutError(timeout_message or f"Timeout of {timeout} ms exceeded.")
                if last_exc is not None and not ignore_exception:
                    # If not configured to ignore, propagate last exception
                    raise last_exc
                raise TimeoutError(timeout_message or f"Timeout of {timeout} ms exceeded.")
            Retry._sleep_ms(interval)

    @staticmethod
    def is_timeout_reached(start_time: float, timeout: int) -> bool:
        """Return whether ``timeout`` milliseconds have passed since ``start_time``.

        :param start_time: Start time from ``time.monotonic()`` (seconds).
        :param timeout: Timeout in milliseconds.
        :return: True if the timeout has been reached, False otherwise.
        """
        return (time.monotonic() - start_time) * 1000.0 > timeout


class ItemRealizer:
    """Realizes virtualized items in a container so they become full members of the automation tree.

    Mirrors C# ``FlaUI.Core.Tools.ItemRealizer``; delegates to the native implementation, which uses
    the Scroll and ItemContainer patterns to walk and realize each item.
    """

    @staticmethod
    @handle_csharp_exceptions
    def realize_items(item_container_element: "AutomationElement") -> None:
        """Realize all virtualized items in the given container element.

        :param item_container_element: The container whose items should be realized.
        """
        from FlaUI.Core.Tools import ItemRealizer as CSItemRealizer  # pyright: ignore

        CSItemRealizer.RealizeItems(item_container_element.raw_element)


class AccessibilityTextResolver:
    """Resolves human-readable text for MSAA accessibility roles and states.

    Mirrors C# ``FlaUI.Core.Tools.AccessibilityTextResolver`` (a thin wrapper over ``oleacc``).
    Roles/states are the C# ``AccessibilityRole`` / ``AccessibilityState`` values, e.g. those
    returned by ``element.patterns.legacy_i_accessible.pattern.role.value``.
    """

    @staticmethod
    def _to_cs(value: Any, cs_enum_name: str) -> Any:
        """Convert an accessibility enum member or integer to the C# enum value.

        :param value: A Python ``AccessibilityRole``/``AccessibilityState`` member, an ``int``, or a raw C# value.
        :param cs_enum_name: Name of the C# enum in ``FlaUI.Core.WindowsAPI``.
        :return: The value as the C# enum type (raw C# values pass through).
        """
        from enum import Enum

        import System  # pyright: ignore
        from FlaUI.Core import WindowsAPI  # pyright: ignore

        if isinstance(value, Enum):
            return value.value
        if isinstance(value, int) and not isinstance(value, System.Enum):
            return System.Enum.ToObject(getattr(WindowsAPI, cs_enum_name), value)
        return value

    @staticmethod
    @handle_csharp_exceptions
    def get_role_text(role: Union["AccessibilityRole", int, Any]) -> str:
        """Return the localized text for an accessibility role.

        :param role: An :class:`~flaui.core.windows_api.AccessibilityRole`, its integer value, or a raw C# value.
        :return: Human-readable role text (e.g. ``"push button"``).
        """
        from FlaUI.Core.Tools import AccessibilityTextResolver as CSResolver  # pyright: ignore

        return CSResolver.GetRoleText(AccessibilityTextResolver._to_cs(role, "AccessibilityRole"))

    @staticmethod
    @handle_csharp_exceptions
    def get_state_bit_text(state: Union["AccessibilityState", int, Any]) -> str:
        """Return the localized text for a single accessibility state bit.

        :param state: An :class:`~flaui.core.windows_api.AccessibilityState` (single bit), its integer value,
            or a raw C# value.
        :return: Human-readable state text (e.g. ``"focused"``).
        """
        from FlaUI.Core.Tools import AccessibilityTextResolver as CSResolver  # pyright: ignore

        return CSResolver.GetStateBitText(AccessibilityTextResolver._to_cs(state, "AccessibilityState"))

    @staticmethod
    @handle_csharp_exceptions
    def get_state_text(state: Union["AccessibilityState", int, Any]) -> str:
        """Return the comma-separated localized text for all set accessibility state flags.

        :param state: An :class:`~flaui.core.windows_api.AccessibilityState`, an integer bit mask (possibly
            multiple flags), or a raw C# value.
        :return: Comma-separated human-readable state text.
        """
        from FlaUI.Core.Tools import AccessibilityTextResolver as CSResolver  # pyright: ignore

        return CSResolver.GetStateText(AccessibilityTextResolver._to_cs(state, "AccessibilityState"))


class WindowsStoreAppLauncher:
    """Launches Windows Store (UWP) apps by their Application User Model ID.

    Mirrors C# ``FlaUI.Core.Tools.WindowsStoreAppLauncher``, which uses the COM
    ``IApplicationActivationManager`` to activate the app.
    """

    @staticmethod
    @handle_csharp_exceptions
    def launch(app_user_model_id: str, arguments: str = "") -> int:
        """Launch a Windows Store app and return its process id.

        :param app_user_model_id: The Application User Model ID of the app to launch.
        :param arguments: Arguments to pass to the app, defaults to an empty string.
        :return: The process id of the launched app.
        """
        from FlaUI.Core.Tools import WindowsStoreAppLauncher as CSLauncher  # pyright: ignore

        return int(CSLauncher.Launch(app_user_model_id, arguments).Id)


class LocalizedStrings:
    """Culture-aware UI strings used by FlaUI (e.g. scroll-bar names per framework/locale).

    Mirrors C# ``FlaUI.Core.Tools.LocalizedStrings``; values are read from the native class, which
    selects strings based on the current OS culture.
    """

    @staticmethod
    def _get(name: str) -> str:
        """Return a named localized string from the C# ``LocalizedStrings`` class.

        :param name: The C# property name (PascalCase).
        :return: The localized string value.
        """
        from FlaUI.Core.Tools import LocalizedStrings as CSLocalizedStrings  # pyright: ignore

        return getattr(CSLocalizedStrings, name)

    @classmethod
    def horizontal_scroll_bar(cls) -> str:
        """Return the localized name of a horizontal scroll bar.

        :return: Localized horizontal scroll-bar name.
        """
        return cls._get("HorizontalScrollBar")

    @classmethod
    def vertical_scroll_bar(cls) -> str:
        """Return the localized name of a vertical scroll bar.

        :return: Localized vertical scroll-bar name.
        """
        return cls._get("VerticalScrollBar")


class SystemInfo:
    """System CPU and memory metrics, implemented in pure Python via :mod:`psutil`.

    Python-native equivalent of C# ``FlaUI.Core.Tools.SystemInfo`` (the C# version uses
    ``PerformanceCounter`` / WMI). Memory values are bytes; percentages are 0-100 floats.
    """

    @staticmethod
    def cpu_usage() -> float:
        """Return the current system-wide CPU utilization as a percentage (0-100).

        :return: CPU usage percentage.
        """
        return psutil.cpu_percent()

    @staticmethod
    def physical_memory_total() -> int:
        """Return the total physical memory in bytes.

        :return: Total physical memory (bytes).
        """
        return psutil.virtual_memory().total

    @staticmethod
    def physical_memory_free() -> int:
        """Return the available physical memory in bytes.

        :return: Available physical memory (bytes).
        """
        return psutil.virtual_memory().available

    @staticmethod
    def physical_memory_used() -> int:
        """Return the used physical memory in bytes.

        :return: Used physical memory (bytes).
        """
        return psutil.virtual_memory().used

    @staticmethod
    def physical_memory_used_percent() -> float:
        """Return the used physical memory as a percentage (0-100).

        :return: Used physical memory percentage.
        """
        return psutil.virtual_memory().percent

    @staticmethod
    def physical_memory_free_percent() -> float:
        """Return the free physical memory as a percentage (0-100).

        :return: Free physical memory percentage.
        """
        return 100.0 - psutil.virtual_memory().percent

    @staticmethod
    def virtual_memory_total() -> int:
        """Return the total virtual (swap/page-file) memory in bytes.

        :return: Total virtual memory (bytes).
        """
        return psutil.swap_memory().total

    @staticmethod
    def virtual_memory_free() -> int:
        """Return the free virtual (swap/page-file) memory in bytes.

        :return: Free virtual memory (bytes).
        """
        return psutil.swap_memory().free

    @staticmethod
    def virtual_memory_used() -> int:
        """Return the used virtual (swap/page-file) memory in bytes.

        :return: Used virtual memory (bytes).
        """
        return psutil.swap_memory().used

    # @staticmethod
    # def
