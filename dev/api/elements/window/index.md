# Window

> [!TIP]
>
> **Usage notes**
>
> - **Bring the window to the front before mouse input.** Clicks land on whatever is on top at that point. When several app windows overlap (for example a test matrix), call `set_foreground()` first.
> - **A stray popup can become the main window.** If a context menu or drop-down is left open, `get_main_window()` may return it instead of your form. See [Menu](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/menu/index.md>).

## flaui.core.automation\_elements.Window

Bases: `AutomationElement`

Class to interact with a window element.

### context\_menu

```
context_menu: Menu
```

Gets the context menu for the window. /// Note: It uses the FrameworkType of the window as lookup logic. Use GetContextMenuByFrameworkType" /\> if you want to control this.

Returns:

| Type | Description |
| --- | --- |
| `Menu` | Context menu item |

### is\_main\_window

```
is_main_window: bool
```

Flag to indicate, if the window is the application's main window. Is used so that it does not need to be looked up again in some cases (e.g. Context Menu).

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if the window is main window else False |

### is\_modal

```
is_modal: bool
```

Gets if the window is modal.

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if window is modal, else False |

### modal\_windows

```
modal_windows: List[Window]
```

Gets a list of all modal child windows.

Returns:

| Type | Description |
| --- | --- |
| `List[Window]` | List of window elements |

### popup

```
popup: Window
```

Gets the current WPF popup window.

Returns:

| Type | Description |
| --- | --- |
| `Window` | Pop up window |

### title

```
title: str
```

Gets the title of the window.

Returns:

| Type | Description |
| --- | --- |
| `str` | Title value |

### title\_bar

```
title_bar: TitleBar
```

Gets the TitleBar of the window.

Returns:

| Type | Description |
| --- | --- |
| `TitleBar` | Title bar element |

### close

```
close() -> None
```

Closes the window.

### get\_context\_menu\_by\_framework\_type

```
get_context_menu_by_framework_type(
    framework_type: FrameworkType,
) -> Menu
```

Gets the context menu by a given FrameworkType.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `framework_type` | `FrameworkType` | Framework Type | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Menu` | Menu item |

### move

```
move(x: int, y: int) -> None
```

Moves the window to the given coordinates.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `x` | `int` | X cordinate | *required* |
| `y` | `int` | Y cordinate | *required* |

### set\_transparency

```
set_transparency(alpha: bytes) -> None
```

Brings the element to the foreground.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `alpha` | `bytes` | Transparency value | *required* |
