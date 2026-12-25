# AutomationBase and UIA facades

## flaui.core.automation\_base.AutomationBase

Bases: `BaseModel`

Delegates to a C\# FlaUI.Core.AutomationBase instance (UIA2 or UIA3).

### automation\_type

```
automation_type: AutomationType
```

Return UIA2 or UIA3 for this automation stack.

### coalesce\_events

```
coalesce_events: CoalesceEventsOptions
```

Get the coalesce-events option.

Returns:

| Type | Description |
| --- | --- |
| `CoalesceEventsOptions` | The current :class:`~flaui.core.definitions.CoalesceEventsOptions`. |

### condition\_factory

```
condition_factory: ConditionFactory
```

Return a Python wrapper around the C\# ConditionFactory.

### connection\_recovery\_behavior

```
connection_recovery_behavior: (
    ConnectionRecoveryBehaviorOptions
)
```

Get the connection recovery behavior.

Returns:

| Type | Description |
| --- | --- |
| `ConnectionRecoveryBehaviorOptions` | The current :class:`~flaui.core.definitions.ConnectionRecoveryBehaviorOptions`. |

### connection\_timeout

```
connection_timeout: int
```

Get the connection timeout.

Returns:

| Type | Description |
| --- | --- |
| `int` | The timeout in milliseconds. |

### event\_library

```
event_library: Any
```

Return the C\# event identifier library.

### mixed\_attribute\_value

```
mixed_attribute_value: Any
```

Return the sentinel for mixed text attributes.

### not\_supported\_value

```
not_supported_value: Any
```

Return the provider-specific sentinel for unsupported values.

### overlay\_manager

```
overlay_manager: 'OverlayManager'
```

Return a Python wrapper around the C\# overlay manager (visual-debugging overlays).

### pattern\_library

```
pattern_library: Any
```

Return the C\# pattern identifier library.

### property\_library

```
property_library: Any
```

Return the C\# property identifier library.

### text\_attribute\_library

```
text_attribute_library: Any
```

Return the C\# text attribute library.

### transaction\_timeout

```
transaction_timeout: int
```

Get the transaction timeout.

Returns:

| Type | Description |
| --- | --- |
| `int` | The timeout in milliseconds. |

### tree\_walker\_factory

```
tree_walker_factory: Any
```

Return the C\# tree walker factory.

### compare

```
compare(
    element1: Union[AutomationElement, Any],
    element2: Union[AutomationElement, Any],
) -> bool
```

Return whether two elements refer to the same underlying UI element.

### dispose

```
dispose() -> None
```

Release automation resources (matches C\# Dispose).

### focused\_element

```
focused_element() -> Optional[AutomationElement]
```

Return the currently focused element, or None when the provider has no focus.

### from\_handle

```
from_handle(hwnd: int) -> AutomationElement
```

Return the element for a window handle (HWND).

### from\_point

```
from_point(point: Point) -> AutomationElement
```

Return the element at the given screen point.

### get\_desktop

```
get_desktop() -> AutomationElement
```

Return the desktop (root) element as a Python AutomationElement.

### register\_focus\_changed\_event

```
register_focus_changed_event(
    action: Callable[[AutomationElement], None],
) -> EventRegistration
```

Register a focus-changed handler.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `action` | `Callable[[AutomationElement], None]` | Callback `(element) -> None` invoked when focus changes. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `EventRegistration` | An :class:`~flaui.core.event_handlers.EventRegistration` handle that keeps the callback alive and can unregister it. |

### unregister\_all\_events

```
unregister_all_events() -> None
```

Remove all registered UI Automation event handlers.

### unregister\_focus\_changed\_event

```
unregister_focus_changed_event(event_handler: Any) -> None
```

Unregister a focus-changed handler returned by :meth:`register_focus_changed_event`.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `event_handler` | `Any` | The :class:`~flaui.core.event_handlers.EventRegistration` returned by :meth:`register_focus_changed_event`, or a raw C\# handler. | *required* |

### validate\_raw\_automation

```
validate_raw_automation(
    v: Any, info: ValidationInfo
) -> Any
```

Reject a missing C\# automation reference.

## flaui.core.automation\_base.wrap\_cs\_automation

```
wrap_cs_automation(raw: Any) -> AutomationBase
```

Wrap an existing C\# AutomationBase (e.g. from AutomationElement.Automation) in Python.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `raw` | `Any` | C\# FlaUI.Core.AutomationBase implementation instance | *required* |

Returns:

| Type | Description |
| --- | --- |
| `AutomationBase` | UIA2Automation or UIA3Automation Python wrapper |

Raises:

| Type | Description |
| --- | --- |
| `TypeError` | If the object is not a supported automation implementation |
| `ValueError` | If raw is None |

## flaui.uia2.automation.UIA2Automation

```
UIA2Automation(raw_automation: Optional[Any] = None)
```

Bases: `AutomationBase`

UIA2 automation stack; wraps a C\# FlaUI.UIA2.UIA2Automation instance.

Create a UIA2 wrapper, constructing C\# UIA2Automation when raw\_automation is omitted.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `raw_automation` | `Optional[Any]` | Existing C\# UIA2Automation instance, or None to construct one | `None` |

## flaui.uia3.automation.UIA3Automation

```
UIA3Automation(raw_automation: Optional[Any] = None)
```

Bases: `AutomationBase`

UIA3 automation stack; wraps a C\# FlaUI.UIA3.UIA3Automation instance.

Create a UIA3 wrapper, constructing C\# UIA3Automation when raw\_automation is omitted.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `raw_automation` | `Optional[Any]` | Existing C\# UIA3Automation instance, or None to construct one | `None` |
