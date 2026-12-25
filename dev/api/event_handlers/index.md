# Event Handlers

Register UI Automation event handlers from Python. The `register_*` methods on [`AutomationElement`](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/automation_element/index.md>) and [`AutomationBase`](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/automation_base/index.md>) return an `EventRegistration` handle that keeps the callback alive and can unregister it (also usable as a context manager).

```
def on_invoked(element, event_id):
    print("invoked!")

registration = button.register_automation_event(
    button.patterns.invoke.pattern.raw_pattern.EventIds.InvokedEvent,
    TreeScope.Element,
    on_invoked,
)
# ... later ...
registration.unregister()
```

## flaui.core.event\_handlers.EventRegistration

```
EventRegistration(
    cs_handler: Any,
    callback: Callable[..., None],
    unregister: Callable[[Any], None],
)
```

Handle to a registered UI Automation event; keeps the callback alive and allows unregistering.

Use it as a context manager or call :meth:`unregister` / :meth:`dispose` when done.

Store the C\# handler and callback and add the registration to the keep-alive registry.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `cs_handler` | `Any` | The C\# event-handler object returned by the native `Register*` call. | *required* |
| `callback` | `Callable[..., None]` | The Python callback bridged to C\# (kept alive to prevent GC). | *required* |
| `unregister` | `Callable[[Any], None]` | A callable that unregisters `cs_handler` from C\#. | *required* |

### is\_active

```
is_active: bool
```

Return whether the registration is still active.

Returns:

| Type | Description |
| --- | --- |
| `bool` | `True` until :meth:`unregister` has been called. |

### raw\_handler

```
raw_handler: Any
```

Return the underlying C\# event-handler object.

Returns:

| Type | Description |
| --- | --- |
| `Any` | The native handler returned by the `Register*` call. |

### \_\_enter\_\_

```
__enter__() -> 'EventRegistration'
```

Return self for use as a context manager.

Returns:

| Type | Description |
| --- | --- |
| `'EventRegistration'` | This registration. |

### \_\_exit\_\_

```
__exit__(*exc: Any) -> None
```

Unregister the handler when leaving the `with` block.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `exc` | `Any` | Exception info (unused). | `()` |

### dispose

```
dispose() -> None
```

Alias for :meth:`unregister` (mirrors the C\# disposable pattern).

### unregister

```
unregister() -> None
```

Unregister the event handler from C\# and drop the keep-alive reference.
