# TreeItem

## flaui.core.automation\_elements.TreeItem

Bases: `AutomationElement`

Class to interact with a treeitem element.

### expand\_collapse\_state

```
expand_collapse_state: ExpandCollapseState
```

Gets the current expand / collapse state.

Returns:

| Type | Description |
| --- | --- |
| `ExpandCollapseState` | Current state enum object |

### is\_checked

```
is_checked: bool
```

Gets if the tree item is checked, if checking is supported.

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if checked else False |

### is\_selected

```
is_selected: bool
```

Value to get/set if this element is selected.

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if selected else False |

### items

```
items: List[TreeItem]
```

All child TreeItem" /\> objects from this TreeItem" /\>.

Returns:

| Type | Description |
| --- | --- |
| `List[TreeItem]` | List of TreeItem elements |

### text

```
text: str
```

The text of the TreeItem" /\>.

Returns:

| Type | Description |
| --- | --- |
| `str` | Text value of element |

### add\_to\_selection

```
add_to_selection() -> TreeItem
```

Add the element to the selection.

Returns:

| Type | Description |
| --- | --- |
| `TreeItem` | TreeItem element |

### collapse

```
collapse() -> None
```

Collapses the element.

### expand

```
expand() -> None
```

Expands the element.

### remove\_from\_selection

```
remove_from_selection() -> TreeItem
```

Remove the element to the selection.

Returns:

| Type | Description |
| --- | --- |
| `TreeItem` | TreeItem element |

### select

```
select() -> None
```

Selects the element.
