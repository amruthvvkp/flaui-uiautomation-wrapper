# Tab

## flaui.core.automation\_elements.Tab

Bases: `AutomationElement`

Class to interact with a tab element.

### selected\_tab\_item

```
selected_tab_item: TabItem
```

The currently selected TabItem

Returns:

| Type | Description |
| --- | --- |
| `TabItem` | TabItem element |

### selected\_tab\_item\_index

```
selected_tab_item_index: int
```

The index of the currently selected TabItem

Returns:

| Type | Description |
| --- | --- |
| `int` | Selected index |

### tab\_items

```
tab_items: List[TabItem]
```

All TabItem objects from this Tab

Returns:

| Type | Description |
| --- | --- |
| `List[TabItem]` | List of TabItem elements |

### select\_tab\_item

```
select_tab_item(
    index: int,
    value: None = None,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> TabItem
```

```
select_tab_item(
    index: None = None,
    value: str = ...,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> TabItem
```

```
select_tab_item(
    index: Optional[int] = None,
    value: Optional[str] = None,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> TabItem
```

Selects a TabItem by index or value

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `index` | `Optional[int]` | Selects by index value | `None` |
| `value` | `Optional[str]` | Selects by tab value | `None` |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

Returns:

| Type | Description |
| --- | --- |
| `TabItem` | The selected TabItem |
