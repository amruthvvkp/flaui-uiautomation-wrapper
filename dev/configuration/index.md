# Configuration & logging

This page covers everything you can configure in FlaUI for Python: logging (both the library's own Python messages and the C\# messages from FlaUI itself), the `FLAUI_*` environment variables, timeouts, and mouse speed.

> [!TIP]
>
> **Every Python snippet on this page runs**
>
> The snippets come from [`examples/pytest/test_configuration.py`](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/blob/master/examples/pytest/test_configuration.py>) and the scripts in [`examples/logging/`](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/tree/master/examples/logging>):
>
> ```
> uv run pytest examples/pytest/test_configuration.py -v
> uv run python examples/logging/stdlib_sink.py
> uv run --with loguru python examples/logging/loguru_sink.py
> uv run --with structlog python examples/logging/structlog_sink.py
> ```

## Logging

### How FlaUI logs

FlaUI for Python logs through the standard library `logging` module, using named loggers under `flaui`:

| Logger | What it records |
| --- | --- |
| `flaui.lib.pythonnet_bridge` | Loading the FlaUI assemblies (DEBUG, one line per DLL), plus one INFO line when setup completes |
| `flaui.core.application` | Main-window lookups and cleanup problems (DEBUG) |
| `flaui.modules.automation` | Cleanup problems when an `Automation` exits (DEBUG) |
| `flaui.core.event_handlers` | Errors inside your UI Automation event callbacks |
| `flaui.csharp` | Messages from FlaUI's **C\#** code, once you [enable them](<#c-logging>) |

The `flaui` logger has a `NullHandler`, so **FlaUI prints nothing and never changes your logging setup** until you configure logging yourself. Because these are ordinary loggers, everything you already do with `logging` works: levels, handlers, filters, `dictConfig`, pytest's `caplog`.

```
import logging

logging.basicConfig(level=logging.INFO)  # your app's normal setup is all FlaUI needs
logging.getLogger("flaui").setLevel(logging.WARNING)  # quieter FlaUI...
logging.getLogger("flaui.csharp").setLevel(logging.DEBUG)  # ...except the C# messages
```

### C\# logging

FlaUI's C\# code has its own logger (`FlaUI.Core.Logging.Logger.Default`), which records things like process launches and application shutdown. It is **off by default**. Turning it on forwards every C\# message to the Python logger `flaui.csharp`, so C\# and Python messages end up in the same place and you control both from Python.

```
from flaui.core.logging import enable_csharp_logging

enable_csharp_logging()  # C# FlaUI -> logging.getLogger("flaui.csharp")
# or forward into a logger of your own, at a level of your choosing:
enable_csharp_logging(logger=logging.getLogger("myapp.flaui"), level="INFO")
```

```
using FlaUI.Core.Logging;

// FlaUI ships ConsoleLogger, DebugLogger, TraceLogger, EventLogger and NullLogger.
Logger.Default = new ConsoleLogger();
Logger.Default.SetLevel(LogLevel.Debug);
```

You can also turn it on without changing any code. Set these environment variables **before** `setup_pythonnet_bridge()` runs:

```
$env:FLAUI_LOG_CSHARP = "1"
$env:FLAUI_LOG_CSHARP_LEVEL = "DEBUG"   # optional: level for the flaui.csharp logger
```

`disable_csharp_logging()` turns it off again. C\# log levels map to Python levels as follows: Trace and Debug become `DEBUG`, Info becomes `INFO`, Warn becomes `WARNING`, Error becomes `ERROR`, and Fatal becomes `CRITICAL`.

A typical C\# message looks like this:

```
DEBUG flaui.csharp: [Launching process:C:\...\WpfApplication.exe] [Working directory:C:\...] ...
DEBUG flaui.csharp: Closing application
```

### Sending logs to a sink

Each example below sends both the Python-side `flaui.*` messages and the `flaui.csharp` messages to one place. Pick the logging library you already use.

Console at INFO, plus every C\# message in its own file:

```
import logging.config

logging.config.dictConfig(
    {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "plain": {"format": "%(asctime)s %(levelname)-7s %(name)s: %(message)s"},
        },
        "handlers": {
            "console": {"class": "logging.StreamHandler", "formatter": "plain", "level": "INFO"},
            "csharp_file": {
                "class": "logging.FileHandler",
                "filename": "flaui-csharp.log",
                "formatter": "plain",
                "level": "DEBUG",
            },
        },
        "loggers": {
            # Every Python-side FlaUI logger: INFO and above to the console.
            "flaui": {"handlers": ["console"], "level": "INFO"},
            # C# FlaUI messages: everything, into their own file (and up to "flaui" for the console).
            "flaui.csharp": {"handlers": ["csharp_file"], "level": "DEBUG"},
        },
    }
)
```

FlaUI logs through the standard library, so loguru's usual intercept handler bridges it. This sends everything to loguru, then writes the C\# messages to a separate JSON-lines file:

```
import inspect
import logging
import sys

from loguru import logger


class InterceptHandler(logging.Handler):
    """Re-emit standard-library log records through loguru (the pattern from loguru's docs)."""

    def emit(self, record: logging.LogRecord) -> None:
        """Forward one record, keeping its level and the caller's location."""
        try:
            level: str | int = logger.level(record.levelname).name
        except ValueError:
            level = record.levelno
        frame, depth = inspect.currentframe(), 0
        while frame and (depth == 0 or frame.f_code.co_filename == logging.__file__):
            frame, depth = frame.f_back, depth + 1
        logger.opt(depth=depth, exception=record.exc_info).bind(source=record.name).log(level, record.getMessage())


# Route the whole "flaui" hierarchy (Python modules + "flaui.csharp") into loguru only.
flaui_logger = logging.getLogger("flaui")
flaui_logger.handlers = [InterceptHandler()]
flaui_logger.setLevel(logging.DEBUG)
flaui_logger.propagate = False

# loguru sinks: a readable console, and a JSON file holding only the C# messages.
logger.remove()
logger.add(sys.stderr, level="INFO", format="{time:HH:mm:ss} {level:<7} {extra[source]}: {message}")
logger.add(
    "flaui-csharp.jsonl", level="DEBUG", serialize=True, filter=lambda r: r["extra"].get("source") == "flaui.csharp"
)
```

structlog's `ProcessorFormatter` formats FlaUI's standard-library records, so FlaUI messages (Python and C\#) and your own structlog events come out as one JSON stream:

```
import logging
import sys

import structlog

shared_processors = [
    structlog.stdlib.add_logger_name,  # "logger": "flaui.csharp", "flaui.core.application", ...
    structlog.stdlib.add_log_level,
    structlog.processors.TimeStamper(fmt="iso"),
]

# Your own structlog loggers and FlaUI's stdlib records share one pipeline and one output.
structlog.configure(
    processors=[*shared_processors, structlog.stdlib.ProcessorFormatter.wrap_for_formatter],
    logger_factory=structlog.stdlib.LoggerFactory(),
)

handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(
    structlog.stdlib.ProcessorFormatter(
        foreign_pre_chain=shared_processors,  # applied to FlaUI's (non-structlog) records
        processors=[structlog.stdlib.ProcessorFormatter.remove_processors_meta, structlog.processors.JSONRenderer()],
    )
)

flaui_logger = logging.getLogger("flaui")
flaui_logger.handlers = [handler]
flaui_logger.setLevel(logging.DEBUG)
flaui_logger.propagate = False

log = structlog.get_logger("flaui.example")  # under "flaui", so it uses the same handler
```

Sample output:

```
{"event": "Python.NET bridge setup complete (FlaUI 5.0.0.0)", "logger": "flaui.lib.pythonnet_bridge", "level": "info", "timestamp": "..."}
{"event": "Closing application", "logger": "flaui.csharp", "level": "debug", "timestamp": "..."}
```

> [!TIP]
>
> **In pytest**
>
> pytest captures `logging` records by default, and they show up in failure reports. To watch them live, run `uv run pytest -o log_cli=true --log-cli-level=DEBUG`, or set `log_cli = true` and `log_cli_level = "INFO"` under `[tool.pytest.ini_options]`. Use `caplog` to assert on them, as `test_enable_csharp_logging` in the example file does.

> [!WARNING]
>
> **Logs can contain sensitive data**
>
> C\# messages include full process paths and working directories. Your own logging of element values can capture whatever is on screen. Treat log files like any other test artifact before uploading them from CI. See the [Security Policy](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/security/index.md#safe-usage-notes>).

## Environment variables

FlaUI reads these settings **once, when it is first imported**, so set them before your first `flaui` import. The `FLAUI_` prefix is required: a plain `BIN_HOME`, for example, is ignored.

| Variable | Default | What it does |
| --- | --- | --- |
| `FLAUI_LOG_CSHARP` | off | Send C\# FlaUI messages to the `flaui.csharp` logger (`1`, `true`, `yes`). |
| `FLAUI_LOG_CSHARP_LEVEL` | unset | Level for the `flaui.csharp` logger (`DEBUG`, `INFO`, ...). |
| `FLAUI_MAIN_WINDOW_TIMEOUT` | unset | How many milliseconds `get_main_window` waits (see [Timeouts](<#timeouts>)). |
| `FLAUI_DPI_AWARE` | on | Use real pixels for coordinates on scaled displays. Turn it off (`0`) only if your process must stay unaware of display scaling. |
| `FLAUI_BIN_HOME` | bundled `flaui/bin` | Load the FlaUI DLLs from another folder. Only use this to test a different FlaUI build; the bridge logs a warning when it is set. |
| `CI` | unset | When set (most CI services set it), the default main-window wait grows from 7 s to 20 s. |

In code, the same values are available as `flaui.lib.config.settings`.

## Timeouts

### Main-window wait

`automation.application.get_main_window(automation)` keeps polling until the application's main window appears. It uses the first of these that is set:

1. `Automation(timeout=...)`, in milliseconds.
2. The `FLAUI_MAIN_WINDOW_TIMEOUT` environment variable, in milliseconds.
3. 7000 ms, or 20000 ms when `CI` is set.

```
with Automation(UIAutomationTypes.UIA3, timeout=15000) as automation:  # wait up to 15 s
    automation.application.launch(str(find_test_app()))
    window = automation.application.get_main_window(automation)
```

```
using var automation = new UIA3Automation();
using var app = Application.Launch(path);
var window = app.GetMainWindow(automation, TimeSpan.FromSeconds(15));
```

### UI Automation transaction and connection timeouts

The UIA3 automation object has two timeouts of its own. The **transaction** timeout limits how long a single call to the target app may take; the default is 20 s. The **connection** timeout limits how long connecting to the app may take; the default is 2 s. Both are .NET `TimeSpan` values. UIA2 does not support them.

```
from datetime import timedelta

base = automation.automation_base  # UIA3 only: UIA2 raises NotSupportedByFrameworkException
print(base.transaction_timeout, base.connection_timeout)  # 20000 2000 (milliseconds) by default
base.transaction_timeout = timedelta(seconds=30)  # or 30000; a raw TimeSpan works too
```

```
var automation = new UIA3Automation();
Console.WriteLine($"{automation.TransactionTimeout} {automation.ConnectionTimeout}");
automation.TransactionTimeout = TimeSpan.FromSeconds(30);
```

### Units at a glance

Different APIs use different units, and C\# uses `TimeSpan` everywhere:

| API | Unit |
| --- | --- |
| `Retry.*(timeout=, interval=)` | milliseconds (int) |
| `Automation(timeout=)`, `FLAUI_MAIN_WINDOW_TIMEOUT`, `wait_while_main_handle_is_missing(timeout=)` | milliseconds (int) |
| `expect(el).to_*(timeout=)` | milliseconds (int) |
| `Wait.until_input_is_processed(...)`, `Wait.until_responsive(...)`, `Wait.while_cursor_is_busy(...)` | seconds (float) |
| `post_wait=` on input methods | `True` (\~100 ms) or seconds (float) |
| `automation_base.transaction_timeout` / `connection_timeout` | milliseconds (int); the setters also accept a `timedelta` or a .NET `TimeSpan` |
| `ComboBox.animation_duration` | milliseconds (int); the setter also accepts a `timedelta` or a .NET `TimeSpan` |

## Mouse speed

Real mouse movement (`Mouse.move_to`, `click(move_mouse=True)`, drag) is animated. These two class settings are FlaUI's C\# `Mouse` settings, so changing them takes effect immediately for every following movement.

```
from flaui.core.input import Mouse

Mouse.move_pixels_per_millisecond = 2.0  # default 0.5; higher moves faster
Mouse.move_pixels_per_step = 10  # default 10; larger steps, fewer intermediate points
```

```
Mouse.MovePixelsPerMillisecond = 2.0;
Mouse.MovePixelsPerStep = 10;
```
