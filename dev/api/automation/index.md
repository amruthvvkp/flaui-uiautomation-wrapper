# Automation

## flaui.modules.automation.Automation

```
Automation(
    ui_automation_type: UIAutomationTypes,
    timeout: Optional[int] = None,
)
```

UIAutomation constructed wrapper for FlaUI usage.

FlaUI is written entirely on C\# .Net, using it directly inside an IDE within a Python project would be painful since intellisense does not pick up the methods/typing hints.

This class is designed to overcome those challenges by providing Python compatible workstream.

Attributes: ui\_automation\_type (UIAutomationTypes): The type of UI automation to use (UIA2 or UIA3). timeout (Optional\[int\]): Milliseconds `application.get_main_window` waits for the main window; `None` uses the `FLAUI_MAIN_WINDOW_TIMEOUT` setting / built-in default. automation\_base (AutomationBase): Python facade for the C\# automation (preferred for typed APIs). cs\_automation (Any): Raw C\# UIA2Automation or UIA3Automation (interop and backward compatibility). cf (ConditionFactory): The condition factory instance. tree\_walker (RawViewWalker): The tree walker instance. application (Application): The application instance.

Initializes the UIAutomation wrapper.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `ui_automation_type` | `UIAutomationTypes` | The type of UI automation to use (UIA2 or UIA3). | *required* |
| `timeout` | `Optional[int]` | Milliseconds `application.get_main_window` waits for the main window. `None` (default) uses `FLAUI_MAIN_WINDOW_TIMEOUT`, else 7000 ms (20000 ms when `CI` is set). | `None` |

### ui\_automation\_type

```
ui_automation_type: UIAutomationTypes
```

Return the UI automation backend (UIA2 or UIA3) this instance was created with.

### \_\_enter\_\_

```
__enter__() -> Automation
```

Enter the runtime context and return the automation instance.

Enables `with Automation(UIAutomationTypes.UIA3) as auto:` usage. The managed application is closed and the underlying C\# automation is disposed automatically on exit.

Returns:

| Type | Description |
| --- | --- |
| `Automation` | This automation instance. |

### \_\_exit\_\_

```
__exit__(
    exc_type: Any, exc_value: Any, traceback: Any
) -> None
```

Exit the runtime context, closing the application and disposing the automation.

Never raises — cleanup failures are swallowed so they cannot mask an exception raised inside the `with` block.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `exc_type` | `Any` | The exception type raised in the context, if any. | *required* |
| `exc_value` | `Any` | The exception instance raised in the context, if any. | *required* |
| `traceback` | `Any` | The traceback for the exception, if any. | *required* |
