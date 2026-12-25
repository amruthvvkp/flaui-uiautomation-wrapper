# Menu

> [!TIP]
>
> **Usage notes**
>
> - **Close context menus when you're done.** A context menu left open is a visible top-level window of the app. Windows can then report it as the app's main window, and `get_main_window()` returns the popup instead of your form. Press Escape until no menu is left before the next step ([\#82](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/issues/82>)).
> - **Checkable menu items on WinForms** don't support the Toggle pattern, so `toggle()`/`is_checked` fail there ([\#78](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/issues/78>)). They work on WPF.
> - **UIA3 + WinForms context menus** are unreliable. Use UIA2 for them ([\#79](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/issues/79>)).

## flaui.core.automation\_elements.Menu

Bases: `AutomationElement`

Class to interact with a menu or menubar element

### is\_win32\_menu

```
is_win32_menu: bool
```

Flag to indicate if the containing menu is a Win32 menu, which needs special handling.

Mirrors C\# `Menu.IsWin32Menu`; :attr:`is_win_menu` is the older alias for the same value.

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if the menu is a Win32 menu, else False |

### is\_win\_menu

```
is_win_menu: bool
```

Flag to indicate if the containing menu is a Win32 menu because that one needs special handling

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if the menu is Win32 model, else False |

### items

```
items: List[MenuItem]
```

Gets all MenuItem which are inside this element.

Returns:

| Type | Description |
| --- | --- |
| `List[MenuItem]` | List of Menu Items |

### get\_item\_by\_name

```
get_item_by_name(name: str) -> MenuItem
```

Gets the menu item by name.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `name` | `str` | Name of the menu item | *required* |

Returns:

| Type | Description |
| --- | --- |
| `MenuItem` | MenuItem element |
