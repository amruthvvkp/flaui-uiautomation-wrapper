# MenuItem

## flaui.core.automation\_elements.MenuItem

Bases: `AutomationElement`

Class to interact with a menu item element.

### is\_checked

```
is_checked: bool
```

Gets if a menu item is checked or unchecked, if checking is supported. /// For some applications, like WPF, setting this property doesn't execute the action that happens when a user clicks the menu item, only the checked state is changed. /// For WPF and Windows Forms applications, if you want to execute the action too, you need to use Invoke() method.

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if checked, else False |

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
| `List[MenuItem]` | MenuItems |

### text

```
text: str
```

Gets the text of the element

Returns:

| Type | Description |
| --- | --- |
| `str` | Element text |

### collapse

```
collapse() -> MenuItem
```

Collapses the element.

Returns:

| Type | Description |
| --- | --- |
| `MenuItem` | MenuItem element |

### expand

```
expand() -> MenuItem
```

Expands the element.

Returns:

| Type | Description |
| --- | --- |
| `MenuItem` | MenuItem element |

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

### invoke

```
invoke() -> MenuItem
```

Invokes the element.

Returns:

| Type | Description |
| --- | --- |
| `MenuItem` | MenuItem element |

### set\_is\_checked

```
set_is_checked(value: bool) -> None
```

Sets if a menu item is checked or unchecked, if checking is supported. /// For some applications, like WPF, setting this property doesn't execute the action that happens when a user clicks the menu item, only the checked state is changed. /// For WPF and Windows Forms applications, if you want to execute the action too, you need to use Invoke() method.

:value: Flag to set

Returns:

| Type | Description |
| --- | --- |
| `None` | None |
