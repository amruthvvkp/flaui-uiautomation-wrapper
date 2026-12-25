# Logging

> [!TIP]
>
> **Guide**
>
> For logger names, environment variables, and complete stdlib / loguru / structlog setups, see [Configuration & logging](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/configuration/index.md>).

Route FlaUI's C\# logging into Python's standard `logging` for unified telemetry. The bridge installs FlaUI's `EventLogger` as `Logger.Default` and forwards its events into a Python logger, so C\# and Python log output land in one configurable destination.

It is **opt-in**: call `enable_csharp_logging()`, or set the environment variable `FLAUI_LOG_CSHARP=1` (optionally `FLAUI_LOG_CSHARP_LEVEL=DEBUG`) before `setup_pythonnet_bridge()` runs.

```
import logging
logging.basicConfig(level=logging.DEBUG)

from flaui.core.logging import enable_csharp_logging
enable_csharp_logging()  # FlaUI C# logs now flow through Python logging
```

## flaui.core.logging

Route FlaUI's C\# logging into Python's standard :mod:`logging` for unified telemetry.

FlaUI (C\#) logs through `FlaUI.Core.Logging.Logger.Default` (an `ILogger`). This module installs FlaUI's own `EventLogger` as that default and subscribes to its `OnLog` event, forwarding every C\# log message into a Python :class:`logging.Logger`. The result: C\# and Python log output land in **one** destination that you configure with the stdlib `logging` module.

(We use `EventLogger` + event subscription rather than subclassing `LoggerBase` because its log hooks are `protected abstract` and cannot be overridden across the pythonnet boundary.)

The bridge is **opt-in**. Enable it explicitly with :func:`enable_csharp_logging`, or set the environment variable `FLAUI_LOG_CSHARP=1` before :func:`~flaui.lib.pythonnet_bridge.setup_pythonnet_bridge` runs (see :data:`flaui.lib.config.settings`).

.. note:: `setup_pythonnet_bridge()` must have run before importing/using this module, because the C\# logging types are only available after the FlaUI DLLs are loaded.

Example::

```
import logging
logging.basicConfig(level=logging.DEBUG)
from flaui.core.logging import enable_csharp_logging
enable_csharp_logging()  # FlaUI C# logs now flow through Python logging
```

### disable\_csharp\_logging

```
disable_csharp_logging() -> None
```

Stop routing C\# logs into Python and restore a silent (`NullLogger`) default.

### enable\_csharp\_logging

```
enable_csharp_logging(
    logger: Optional[Logger] = None,
    level: Optional[str] = None,
) -> "EventLogger"
```

Install FlaUI's `EventLogger` as the default and forward its events into Python logging.

All FlaUI C\# log output is emitted at every level (the C\# side gates nothing); the Python `logging` configuration decides what is actually recorded, giving you a single place to control verbosity and destinations. Calling this again replaces any previously installed sink.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `logger` | `Optional[Logger]` | Python logger to forward into; defaults to `logging.getLogger("flaui.csharp")`. | `None` |
| `level` | `Optional[str]` | Optional Python level name (e.g. `"DEBUG"`) applied to `logger`. | `None` |

Returns:

| Type | Description |
| --- | --- |
| `'EventLogger'` | The installed C\# `EventLogger` instance (also set as `Logger.Default`). |

### maybe\_enable\_from\_settings

```
maybe_enable_from_settings() -> None
```

Enable the C\# log sink if `FLAUI_LOG_CSHARP` is set (called during bridge setup).

No-op when the flag is off. Failures are swallowed (logging must never break automation setup).
