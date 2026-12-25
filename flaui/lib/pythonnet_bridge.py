"""This module provides a bridge between Python and .NET using Python.NET."""

import ctypes
import logging

import clr
from System.Reflection import Assembly  # pyright: ignore[reportMissingImports]

from flaui.lib import config

logger = logging.getLogger(__name__)

# Global variable to hold the FlaUI C# version
FLAUI_CSHARP_VERSION = None


def _use_physical_pixels() -> None:
    """Make this process DPI aware, so coordinates are real pixels on scaled displays.

    UIA2 and FlaUI's screen capture do this by themselves, UIA3 does not. Without it, a UIA3 process would
    switch from scaled-down coordinates to real pixels at its first screenshot, and points saved earlier
    would be wrong. Windows ignores the call when the process has already chosen its DPI awareness.
    """
    if config.settings.DPI_AWARE:
        ctypes.windll.user32.SetProcessDPIAware()


def setup_pythonnet_bridge() -> None:
    """
    Sets up Python.NET bridge for FlaUI and automation dependencies for UI Automation
    so that the interlinked C# .NET dependencies are injected into the Python environment
    listed under flaui/bin folder. Also makes the process DPI aware unless ``FLAUI_DPI_AWARE`` is off.

    :raises err: On failure to load the existing C# dependencies listed under flaui/bin
    """
    bin_home = config.settings.BIN_HOME
    if bin_home != config.DEFAULT_BIN_HOME:
        logger.warning("Loading FlaUI assemblies from FLAUI_BIN_HOME=%s instead of the bundled DLLs", bin_home)
    _use_physical_pixels()
    global FLAUI_CSHARP_VERSION  # pylint: disable=global-statement  # module-level version record
    try:
        for _ in bin_home.glob("*.dll"):
            clr.AddReference(_.as_posix())  # pyright: ignore
            clr.AddReference(_.stem)  # pyright: ignore
            assembly = Assembly.LoadFile(_.as_posix())
            version = assembly.GetName().Version
            logger.debug("Added %s v%s DLL to Python.NET bridge", _.name, version)
            if _.name == "FlaUI.Core.dll":
                FLAUI_CSHARP_VERSION = str(version)
    except Exception as err:
        logger.exception("Failed to setup Python.NET bridge: %s", err)
        raise err
    logger.info("Python.NET bridge setup complete (FlaUI %s)", FLAUI_CSHARP_VERSION)

    # Opt-in: route C# logging into Python logging when FLAUI_LOG_CSHARP is set. Imported lazily
    # because it depends on the FlaUI DLLs that were just loaded above.
    from flaui.core.logging import maybe_enable_from_settings

    maybe_enable_from_settings()
