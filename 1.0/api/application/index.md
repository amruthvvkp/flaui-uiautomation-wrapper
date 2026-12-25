# Application

## flaui.core.application.Application

Wrapper for an application which should be automated

### close\_timeout

```
close_timeout: int
```

The timeout to wait to close an application gracefully.

Returns:

| Type | Description |
| --- | --- |
| `int` | Timeout in milliseconds |

### exit\_code

```
exit_code: int
```

Fetches Exit code of the application. Exit code is only available once the application is closed/terminated.

Returns:

| Type | Description |
| --- | --- |
| `int` | Exit code |

### has\_exited

```
has_exited: bool
```

Gets a value indicating whether the associated process has been terminated.

Returns:

| Type | Description |
| --- | --- |
| `bool` | Exit flag |

### is\_store\_app

```
is_store_app: bool
```

Flag to indicate, if the application is a windows store app.

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if app is a Windows Store App else False |

### main\_window\_handle

```
main_window_handle: int
```

The current handle (Win32) of the application's main window. Can be IntPtr.Zero if no main window is currently available.

Returns:

| Type | Description |
| --- | --- |
| `int` | Main handle ID |

### name

```
name: str
```

The name of the application's process.

Returns:

| Type | Description |
| --- | --- |
| `str` | Application process name |

### process\_id

```
process_id: int
```

The process id of the application

Returns:

| Type | Description |
| --- | --- |
| `int` | Application Process ID |

### \_\_enter\_\_

```
__enter__() -> 'Application'
```

Enter the runtime context and return the application instance.

Enables `with Application() as app:` usage. Launch or attach to a process inside the `with` block; the application is closed and disposed automatically on exit.

Returns:

| Type | Description |
| --- | --- |
| `'Application'` | This application instance. |

### \_\_exit\_\_

```
__exit__(
    exc_type: Any, exc_value: Any, traceback: Any
) -> None
```

Exit the runtime context, gracefully closing then disposing the application.

Mirrors the C\# `IDisposable` contract: attempts a graceful `close` first, then falls back to `dispose`. Never raises — cleanup failures are swallowed so they cannot mask an exception raised inside the `with` block.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `exc_type` | `Any` | The exception type raised in the context, if any. | *required* |
| `exc_value` | `Any` | The exception instance raised in the context, if any. | *required* |
| `traceback` | `Any` | The traceback for the exception, if any. | *required* |

### attach

```
attach(process: Union[str, int]) -> 'Application'
```

Attaches to a given process id.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `process` | `Union[str, int]` | The id/process/path of executable of the process to attach to. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `'Application'` | This application, so calls can be chained. |

### attach\_or\_launch

```
attach_or_launch(process: Union[str, int]) -> 'Application'
```

Attaches or launches the given process.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `process` | `Union[str, int]` | The id/process/path of executable of the process to attach to. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `'Application'` | This application, so calls can be chained. |

### attach\_to

```
attach_to(process: Union[str, int]) -> 'Application'
```

Attach to a process with a new :class:`Application` (C\# `Application.Attach`).

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `process` | `Union[str, int]` | The id/process/path of executable of the process to attach to. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `'Application'` | The new application. |

### close

```
close(kill_if_close_fails: bool = True) -> bool
```

Closes the application. Force-closes it after a small timeout.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `kill_if_close_fails` | `bool` | A flag to indicate if the process should be killed if closing fails within the timeout, defaults to True | `True` |

Returns:

| Type | Description |
| --- | --- |
| `bool` | Returns true if the application was closed normally and false if it could not be closed gracefully. |

### dispose

```
dispose() -> None
```

Disposes the application.

### get\_all\_top\_level\_windows

```
get_all_top_level_windows(
    automation: Union[AutomationBase, Automation, Any],
) -> List[Window]
```

Gets all top level windows from the application.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `automation` | `Union[AutomationBase, Automation, Any]` | The automation object to use. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `List[Window]` | Get's all top level windows form the application |

### get\_main\_window

```
get_main_window(
    automation: Union[AutomationBase, Automation, Any],
) -> Window
```

Gets the main window of the applications process.

The wait is `Automation(timeout=...)` when the high-level `Automation` is passed and has a timeout, else the `FLAUI_MAIN_WINDOW_TIMEOUT` setting, else 7000 ms (20000 ms when the `CI` environment variable is set, because CI hosts are slower to show windows).

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `automation` | `Union[AutomationBase, Automation, Any]` | The automation object to use. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Window` | The main window object as Window element. |

Raises:

| Type | Description |
| --- | --- |
| `RuntimeError` | If the process exits or no main window appears within the timeout. |
| `FlaUIException` | The translated C\# error (see :mod:`flaui.lib.exceptions`) when the last `GetMainWindow` attempt failed with a .NET exception. |

### kill

```
kill() -> None
```

Kills the applications and waits until it is closed.

### launch

```
launch(
    executable: str,
    arguments: Optional[str] = None,
    *,
    wait_for_main_window: bool = True,
) -> "Application"
```

Launches the given executable.

By default this waits up to 2 seconds for a main window, and falls back to attach-or-launch when no process id is available, which suits desktop apps. Pass `wait_for_main_window=False` for programs without a window or that exit quickly: the process is started exactly once and the call returns straight away, like C\# `Application.Launch`.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `executable` | `str` | The executable to launch. | *required* |
| `arguments` | `Optional[str]` | Arguments to executable, defaults to None | `None` |
| `wait_for_main_window` | `bool` | Whether to wait for a main window before returning, defaults to True | `True` |

Returns:

| Type | Description |
| --- | --- |
| `'Application'` | This application, so calls can be chained. |

### launch\_new

```
launch_new(
    executable: str,
    arguments: Optional[str] = None,
    *,
    wait_for_main_window: bool = True,
) -> "Application"
```

Launch the given executable in a new :class:`Application` (C\# `Application.Launch`).

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `executable` | `str` | The executable to launch. | *required* |
| `arguments` | `Optional[str]` | Arguments to executable, defaults to None | `None` |
| `wait_for_main_window` | `bool` | Whether to wait for a main window, see :meth:`launch`, defaults to True | `True` |

Returns:

| Type | Description |
| --- | --- |
| `'Application'` | The new application. |

### launch\_store\_app

```
launch_store_app(
    app_user_model_id: str, arguments: Optional[str] = None
) -> "Application"
```

Launches a store application.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `app_user_model_id` | `str` | The app id of the application to launch. | *required* |
| `arguments` | `Optional[str]` | The arguments to pass to the application., defaults to None | `None` |

Returns:

| Type | Description |
| --- | --- |
| `'Application'` | This application, so calls can be chained. |

### wait\_while\_busy

```
wait_while_busy(timeout: Optional[int] = None) -> bool
```

Waits as long as the application is busy.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `timeout` | `Optional[int]` | An optional timeout in milliseconds. If null is passed, the timeout is infinite., defaults to None | `None` |

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if the application is idle, else False. |

### wait\_while\_main\_handle\_is\_missing

```
wait_while_main_handle_is_missing(
    timeout: Optional[int] = None,
) -> bool
```

Waits until the main handle is set.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `timeout` | `Optional[int]` | An optional timeout in milliseconds. If null is passed, the timeout is infinite., defaults to None | `None` |

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if a main window handle is found, else False. |
