# Wait

## flaui.core.input.Wait

Various helper tools used in various places, wrapper over Wait class in FlaUI.Core.Input namespace

### until\_input\_is\_processed

```
until_input_is_processed(
    timeout_in_secs: Optional[float] = None,
) -> None
```

Waits a little to allow inputs (mouse, keyboard, ...) to be processed.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `timeout_in_secs` | `Optional[float]` | An optional timeout in **seconds**. If no value or None is passed, the timeout is 100ms. | `None` |

### until\_responsive

```
until_responsive(
    automation_element: AutomationElement,
    timeout_in_secs: Optional[float] = None,
) -> bool
```

Wait until the window that owns the element accepts input again.

Mirrors C\# `Wait.UntilResponsive(AutomationElement, TimeSpan)`.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `automation_element` | `AutomationElement` | The element (usually a window) to wait for. A raw C\# element works too. | *required* |
| `timeout_in_secs` | `Optional[float]` | How long to wait, in **seconds**, defaults to `Wait.DEFAULT_TIMEOUT` (1 s). | `None` |

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if the element became responsive in time, False otherwise. |

### until\_responsive\_hwnd

```
until_responsive_hwnd(
    hwnd: Any, timeout_in_secs: Optional[float] = None
) -> bool
```

Wait until the window with the given native handle accepts input again.

Mirrors C\# `Wait.UntilResponsive(IntPtr, TimeSpan)`.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `hwnd` | `Any` | The window handle, as an `int` (e.g. `app.main_window_handle`) or `IntPtr`. | *required* |
| `timeout_in_secs` | `Optional[float]` | How long to wait, in **seconds**, defaults to `Wait.DEFAULT_TIMEOUT` (1 s). | `None` |

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if the window became responsive in time, False otherwise. |

### while\_cursor\_is\_busy

```
while_cursor_is_busy(
    timeout_in_secs: float = 30.0,
    poll_interval_secs: float = 0.1,
) -> bool
```

Wait while the global mouse cursor shows a busy/loading state.

Many large desktop applications show the *wait* (hourglass/spinner) or *app-starting* cursor while a new window loads its data. Calling this after navigating between screens avoids the sync issues that `WaitWhileBusy` / `UntilResponsive` miss, by polling the actual cursor the OS is showing until it returns to a non-busy shape (or the timeout elapses).

Implemented in pure Python via Win32 `GetCursorInfo` (no C\# dependency), per the project's preference for Python for non-core system utilities.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `timeout_in_secs` | `float` | Maximum time to wait for the cursor to become idle. | `30.0` |
| `poll_interval_secs` | `float` | How often to poll the cursor state, in seconds. | `0.1` |

Returns:

| Type | Description |
| --- | --- |
| `bool` | `True` if the cursor became idle within the timeout, `False` if it timed out while still busy. Also returns `True` when the cursor state cannot be read. |
