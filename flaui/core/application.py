"""
This module provides a wrapper for the Application class from the object <class 'FlaUI.Core.Application'> from the module - FlaUI.Core.
It contains methods to launch, attach, kill, dispose, and close an application. It also provides properties to get the name, process ID, exit code, and main window handle of the application.
"""

from __future__ import annotations

from datetime import timedelta
import logging
import os
import time
from typing import TYPE_CHECKING, Any, List, Optional, Union

from flaui.core.automation_elements import Window

# isort: off
from FlaUI.Core import Application as CSApplication  # pyright: ignore
from FlaUI.Core import AutomationBase as CSAutomationBase  # pyright: ignore
# isort: on

from flaui.core.automation_base import AutomationBase as PyAutomationBase
from flaui.lib.collections import TypeCast
from flaui.lib.config import settings
from flaui.lib.exceptions import handle_csharp_exceptions

if TYPE_CHECKING:
    from flaui.modules.automation import Automation

logger = logging.getLogger(__name__)


def _coerce_cs_automation(automation: Any) -> Any:
    """Resolve a C# FlaUI.Core.AutomationBase from common Python wrapper shapes."""
    if isinstance(automation, CSAutomationBase):
        return automation
    if isinstance(automation, PyAutomationBase):
        return automation.raw_automation
    if hasattr(automation, "cs_automation"):
        return automation.cs_automation
    raise AttributeError(
        "Invalid automation object: expected C# AutomationBase, flaui.core.automation_base.AutomationBase, "
        "or an object with attribute cs_automation"
    )


#: Main-window wait used when neither ``Automation(timeout=...)`` nor ``FLAUI_MAIN_WINDOW_TIMEOUT`` is set.
DEFAULT_MAIN_WINDOW_TIMEOUT_MS = 7000
#: Same default on CI hosts (the ``CI`` environment variable is set), which are slower to show windows.
DEFAULT_CI_MAIN_WINDOW_TIMEOUT_MS = 20000


def _main_window_timeout_ms(automation: Any) -> int:
    """Resolve how long ``get_main_window`` waits, in milliseconds.

    Precedence: the high-level ``Automation(timeout=...)`` value, then the ``FLAUI_MAIN_WINDOW_TIMEOUT``
    setting, then the built-in default (longer when the ``CI`` environment variable is set).

    :param automation: The automation object passed to ``get_main_window``.
    :return: The wait in milliseconds.
    """
    explicit = getattr(automation, "timeout", None)
    if isinstance(explicit, int) and not isinstance(explicit, bool):
        return explicit
    if settings.MAIN_WINDOW_TIMEOUT is not None:
        return settings.MAIN_WINDOW_TIMEOUT
    return DEFAULT_CI_MAIN_WINDOW_TIMEOUT_MS if os.environ.get("CI") else DEFAULT_MAIN_WINDOW_TIMEOUT_MS


class Application:
    """
    Wrapper for an application which should be automated
    """

    raw_application = CSApplication

    def __enter__(self) -> "Application":
        """Enter the runtime context and return the application instance.

        Enables ``with Application() as app:`` usage. Launch or attach to a process inside the
        ``with`` block; the application is closed and disposed automatically on exit.

        :return: This application instance.
        """
        return self

    def __exit__(self, exc_type: Any, exc_value: Any, traceback: Any) -> None:
        """Exit the runtime context, gracefully closing then disposing the application.

        Mirrors the C# ``IDisposable`` contract: attempts a graceful ``close`` first, then falls
        back to ``dispose``. Never raises — cleanup failures are swallowed so they cannot mask an
        exception raised inside the ``with`` block.

        :param exc_type: The exception type raised in the context, if any.
        :param exc_value: The exception instance raised in the context, if any.
        :param traceback: The traceback for the exception, if any.
        """
        # Nothing was launched/attached, so there is no live process to clean up.
        if self.raw_application is CSApplication:
            return
        try:
            self.close()
        except Exception:
            try:
                self.dispose()
            except Exception:
                logger.debug("Application cleanup failed during context exit", exc_info=True)

    @property
    @handle_csharp_exceptions
    def name(self) -> str:
        """The name of the application's process.

        :return: Application process name
        """
        return self.raw_application.Name

    @property
    @handle_csharp_exceptions
    def process_id(self) -> int:
        """The process id of the application

        :return: Application Process ID
        """
        return self.raw_application.ProcessId

    @property
    @handle_csharp_exceptions
    def is_store_app(self) -> bool:
        """Flag to indicate, if the application is a windows store app.

        :return: True if app is a Windows Store App else False
        """
        return self.raw_application.IsStoreApp

    @property
    @handle_csharp_exceptions
    def has_exited(self) -> bool:
        """Gets a value indicating whether the associated process has been terminated.

        :return: Exit flag
        """
        return self.raw_application.HasExited

    @property
    @handle_csharp_exceptions
    def main_window_handle(self) -> int:
        """The current handle (Win32) of the application's main window. Can be IntPtr.Zero if no main window is currently available.

        :return: Main handle ID
        """
        return self.raw_application.MainWindowHandle

    @property
    @handle_csharp_exceptions
    def exit_code(self) -> int:
        """
        Fetches Exit code of the application.
        Exit code is only available once the application is closed/terminated.

        :return: Exit code
        """
        return self.raw_application.ExitCode

    @property
    @handle_csharp_exceptions
    def close_timeout(self) -> int:
        """The timeout to wait to close an application gracefully.

        :return: Timeout in milliseconds
        """
        return TypeCast.py_timespan_ms(self.raw_application.CloseTimeout)

    @close_timeout.setter
    @handle_csharp_exceptions
    def close_timeout(self, value: Union[int, timedelta, Any]) -> None:
        """The timeout to wait to close an application gracefully.

        :param value: Timeout in milliseconds (or a :class:`~datetime.timedelta` / raw C# ``TimeSpan``)
        """
        self.raw_application.CloseTimeout = TypeCast.cs_timespan(value)

    @handle_csharp_exceptions
    def get_all_top_level_windows(self, automation: Union[PyAutomationBase, Automation, Any]) -> List[Window]:
        """Gets all top level windows from the application.

        :param automation: The automation object to use.
        :return: Get's all top level windows form the application
        """
        parsed = self.raw_application.GetAllTopLevelWindows(_coerce_cs_automation(automation))
        return [Window(raw_element=element) for element in parsed]

    @handle_csharp_exceptions
    def get_main_window(self, automation: Union[PyAutomationBase, Automation, Any]) -> Window:
        """Gets the main window of the applications process.

        The wait is ``Automation(timeout=...)`` when the high-level ``Automation`` is passed and has a
        timeout, else the ``FLAUI_MAIN_WINDOW_TIMEOUT`` setting, else 7000 ms (20000 ms when the ``CI``
        environment variable is set, because CI hosts are slower to show windows).

        :param automation: The automation object to use.
        :return: The main window object as Window element.
        :raises RuntimeError: If the process exits or no main window appears within the timeout.
        :raises FlaUIException: The translated C# error (see :mod:`flaui.lib.exceptions`) when the last
            ``GetMainWindow`` attempt failed with a .NET exception.
        """
        _automation = _coerce_cs_automation(automation)
        total_timeout_ms = _main_window_timeout_ms(automation)
        poll_interval_ms = 200
        deadline = time.time() + (total_timeout_ms / 1000.0)

        # Initial wait for main handle (never longer than the overall budget)
        try:
            self.wait_while_main_handle_is_missing(timeout=min(3000, total_timeout_ms))
        except Exception:
            logger.debug("Initial wait for the main window handle failed", exc_info=True)

        last_err: Optional[Exception] = None
        while time.time() < deadline:
            # If process exited or no process associated, break out with error
            try:
                if self.has_exited:
                    last_err = RuntimeError("Application process has exited before main window was available")
                    break
                # ProcessId can be 0 when not yet associated
                if not self.process_id:
                    # small sleep and continue until association is ready
                    time.sleep(poll_interval_ms / 1000.0)
                    continue
            except Exception as proc_err:
                last_err = proc_err  # store and try once more

            # Try to get the main window
            try:
                win = self.raw_application.GetMainWindow(_automation, TypeCast.cs_timespan(poll_interval_ms))
                if win is not None:
                    return Window(raw_element=win)
            except Exception as e:
                last_err = e

            # If main handle still missing, wait a bit and retry
            try:
                if not self.main_window_handle:
                    self.wait_while_main_handle_is_missing(timeout=poll_interval_ms)
            except Exception:
                # swallow and retry
                logger.debug("Waiting for the main window handle failed; retrying", exc_info=True)
            time.sleep(poll_interval_ms / 1000.0)

        # Final attempt before giving up
        try:
            win = self.raw_application.GetMainWindow(_automation, TypeCast.cs_timespan(1000))
            if win is not None:
                return Window(raw_element=win)
        except Exception as e:
            last_err = e

        logger.debug("No main window after %s ms: %s", total_timeout_ms, last_err)
        if last_err:
            raise last_err
        raise RuntimeError("Failed to get main window: unknown error")

    @classmethod
    def launch_new(
        cls, executable: str, arguments: Optional[str] = None, *, wait_for_main_window: bool = True
    ) -> "Application":
        """Launch the given executable in a new :class:`Application` (C# ``Application.Launch``).

        :param executable: The executable to launch.
        :param arguments: Arguments to executable, defaults to None
        :param wait_for_main_window: Whether to wait for a main window, see :meth:`launch`, defaults to True
        :return: The new application.
        """
        return cls().launch(executable, arguments, wait_for_main_window=wait_for_main_window)

    @classmethod
    def attach_to(cls, process: Union[str, int]) -> "Application":
        """Attach to a process with a new :class:`Application` (C# ``Application.Attach``).

        :param process: The id/process/path of executable of the process to attach to.
        :return: The new application.
        """
        return cls().attach(process)

    @handle_csharp_exceptions
    def launch(
        self, executable: str, arguments: Optional[str] = None, *, wait_for_main_window: bool = True
    ) -> "Application":
        """Launches the given executable.

        By default this waits up to 2 seconds for a main window, and falls back to attach-or-launch when no
        process id is available, which suits desktop apps. Pass ``wait_for_main_window=False`` for programs
        without a window or that exit quickly: the process is started exactly once and the call returns
        straight away, like C# ``Application.Launch``.

        :param executable: The executable to launch.
        :param arguments: Arguments to executable, defaults to None
        :param wait_for_main_window: Whether to wait for a main window before returning, defaults to True
        :return: This application, so calls can be chained.
        """
        self.raw_application = self.raw_application.Launch(executable, arguments)
        if not wait_for_main_window:
            return self
        # Allow process association and main handle to stabilize for simple apps like Notepad
        try:
            self.wait_while_main_handle_is_missing(2000)
        except Exception:
            logger.debug("Main window handle did not appear after launch", exc_info=True)
        # Fallback: Some modern Windows apps may require AttachOrLaunch to bind process
        try:
            pid = self.process_id
        except Exception:
            pid = 0
        if not pid:
            try:
                self.attach_or_launch(executable)
                self.wait_while_main_handle_is_missing(2000)
            except Exception:
                logger.debug("attach_or_launch fallback failed for %s", executable, exc_info=True)
        return self

    @handle_csharp_exceptions
    def launch_store_app(self, app_user_model_id: str, arguments: Optional[str] = None) -> "Application":
        """Launches a store application.

        :param app_user_model_id: The app id of the application to launch.
        :param arguments: The arguments to pass to the application., defaults to None
        :return: This application, so calls can be chained.
        """
        self.raw_application = self.raw_application.LaunchStoreApp(app_user_model_id, arguments)
        return self

    @handle_csharp_exceptions
    def attach(self, process: Union[str, int]) -> "Application":
        """Attaches to a given process id.

        :param process: The id/process/path of executable of the process to attach to.
        :return: This application, so calls can be chained.
        """
        self.raw_application = self.raw_application.Attach(process)
        return self

    @handle_csharp_exceptions
    def attach_or_launch(self, process: Union[str, int]) -> "Application":
        """Attaches or launches the given process.

        :param process: The id/process/path of executable of the process to attach to.
        :return: This application, so calls can be chained.
        """
        from System.Diagnostics import ProcessStartInfo  # pyright: ignore

        _process = ProcessStartInfo(process)
        self.raw_application = self.raw_application.AttachOrLaunch(_process)
        return self

    @handle_csharp_exceptions
    def kill(self) -> None:
        """Kills the applications and waits until it is closed."""
        self.raw_application.Kill()

    @handle_csharp_exceptions
    def dispose(self) -> None:
        """Disposes the application."""
        self.raw_application.Dispose()

    @handle_csharp_exceptions
    def close(self, kill_if_close_fails: bool = True) -> bool:
        """Closes the application. Force-closes it after a small timeout.

        :param kill_if_close_fails: A flag to indicate if the process should be killed if closing fails within the timeout, defaults to True
        :return: Returns true if the application was closed normally and false if it could not be closed gracefully.
        """
        return self.raw_application.Close(kill_if_close_fails)

    @handle_csharp_exceptions
    def wait_while_main_handle_is_missing(self, timeout: Optional[int] = None) -> bool:
        """Waits until the main handle is set.

        :param timeout: An optional timeout in milliseconds. If null is passed, the timeout is infinite., defaults to None
        :return: True if a main window handle is found, else False.
        """
        return self.raw_application.WaitWhileMainHandleIsMissing(TypeCast.cs_timespan(timeout) if timeout else timeout)

    @handle_csharp_exceptions
    def wait_while_busy(self, timeout: Optional[int] = None) -> bool:
        """Waits as long as the application is busy.

        :param timeout: An optional timeout in milliseconds. If null is passed, the timeout is infinite., defaults to None
        :return: True if the application is idle, else False.
        """
        return self.raw_application.WaitWhileBusy(TypeCast.cs_timespan(timeout) if timeout else timeout)
