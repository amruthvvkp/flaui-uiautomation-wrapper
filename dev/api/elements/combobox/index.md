# ComboBox

> [!WARNING]
>
> **WinForms combo boxes don't work through UI Automation**
>
> On WinForms, with both UIA2 and UIA3, `items` comes back empty, `select(index)` raises `ElementNotFound`, and `expand()` leaves the box collapsed. The bug is in Windows/.NET, not in FlaUI or this wrapper, and upstream FlaUI skips its WinForms combo box tests for the same reason ([\#75](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/issues/75>)). WPF combo boxes work normally.

> [!TIP]
>
> **Usage notes**
>
> - **Bring the window to the front first.** A WPF drop-down closes as soon as its window loses focus, for example when another window overlaps it. Call `set_foreground()` on the window before `expand()`.
> - **Wait for the state, not a fixed sleep.** The drop-down animates open. Poll `expand_collapse_state` with `Retry.while_` until it reports `ExpandCollapseState.Expanded`.
> - **Editable combo boxes** take text through `editable_text`; setting it selects the matching item.

## flaui.core.automation\_elements.ComboBox

Bases: `AutomationElement`

Class to interact with a combobox element

### animation\_duration

```
animation_duration: int
```

Timespan to wait until the animation for opening/closing is finished.

Returns:

| Type | Description |
| --- | --- |
| `int` | The duration in milliseconds |

### editable\_text

```
editable_text: str
```

The text of the editable element inside the combobox. Only works if the combobox is editable.

Returns:

| Type | Description |
| --- | --- |
| `str` | Editable text of the element |

### expand\_collapse\_state

```
expand_collapse_state: ExpandCollapseState
```

Gets the ExpandCollapseStateof the element

Returns:

| Type | Description |
| --- | --- |
| `ExpandCollapseState` | Expand/Collapse state |

### is\_editable

```
is_editable: bool
```

Flag which indicates, if the combobox is editable or not

Returns:

| Type | Description |
| --- | --- |
| `bool` | True If element editable, else False |

### is\_read\_only

```
is_read_only: bool
```

Flag which indicates, if the combobox is read-only or not

Returns:

| Type | Description |
| --- | --- |
| `bool` | True If element read-only, else False |

### items

```
items: List[ComboBoxItem]
```

Gets all available items from the ComboBox element

Returns:

| Type | Description |
| --- | --- |
| `List[ComboBoxItem]` | Item |

### selected\_item

```
selected_item: ComboBoxItem
```

Gets the first selected item or null otherwise

Returns:

| Type | Description |
| --- | --- |
| `ComboBoxItem` | Selected item |

### selected\_items

```
selected_items: List[str]
```

Gets all selected items

Returns:

| Type | Description |
| --- | --- |
| `List[str]` | Selected items |

### value

```
value: str
```

Selected value of the Combobox element

Returns:

| Type | Description |
| --- | --- |
| `str` | Element selected value |

### collapse

```
collapse() -> None
```

Collapses the element

### expand

```
expand() -> None
```

Expands the element

### select

```
select(value: Union[int, str]) -> ComboBoxItem
```

Select an item by index, or the first item which matches the given text.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `Union[int, str]` | Index of the item, or the text to search for. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `ComboBoxItem` | The selected item. |

Raises:

| Type | Description |
| --- | --- |
| `ElementNotFound` | When no item has that index or text. WinForms combo boxes expose no items to UI Automation, so selecting by index always ends here. |
