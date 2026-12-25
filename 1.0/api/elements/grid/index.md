# Grid

## flaui.core.automation\_elements.Grid

Bases: `AutomationElement`

Element for grids and tables

### column\_count

```
column_count: int
```

Gets the total column count.

Returns:

| Type | Description |
| --- | --- |
| `int` | Column Count |

### column\_headers

```
column_headers: List[AutomationElement]
```

Gets all column header elements.

Returns:

| Type | Description |
| --- | --- |
| `List[AutomationElement]` | List of column header elements |

### header

```
header: GridHeader
```

Gets the header item.

Returns:

| Type | Description |
| --- | --- |
| `GridHeader` | Header item |

### row\_count

```
row_count: int
```

Gets the total row count.

Returns:

| Type | Description |
| --- | --- |
| `int` | Row Count |

### row\_headers

```
row_headers: List[AutomationElement]
```

Gets all row header elements.

Returns:

| Type | Description |
| --- | --- |
| `List[AutomationElement]` | List of row header elements |

### row\_or\_column\_major

```
row_or_column_major: RowOrColumnMajor
```

Gets whether the data should be read primarily by row or by column.

Returns:

| Type | Description |
| --- | --- |
| `RowOrColumnMajor` | Row/Column |

### rows

```
rows: List[GridRow]
```

Returns the rows which are currently visible to UIA. Might not be the full list (eg. in virtualized lists)! /// Use "GetRowByIndex" to make sure to get the correct row.

Returns:

| Type | Description |
| --- | --- |
| `List[GridRow]` | List of GridRow elements |

### selected\_item

```
selected_item: GridRow
```

Gets the first selected item or null otherwise.

Returns:

| Type | Description |
| --- | --- |
| `GridRow` | GridRow element if selected, else None |

### selected\_items

```
selected_items: List[GridRow]
```

Gets all selected items.

Returns:

| Type | Description |
| --- | --- |
| `List[GridRow]` | List of GridRow elements |

### add\_to\_selection

```
add_to_selection(
    row_index: int,
    column_index: None = None,
    text_to_find: None = None,
) -> "GridRow"
```

```
add_to_selection(
    row_index: None = None,
    column_index: int = ...,
    text_to_find: str = ...,
) -> "GridRow"
```

```
add_to_selection(
    row_index: Optional[int] = None,
    column_index: Optional[int] = None,
    text_to_find: Optional[str] = None,
) -> GridRow
```

Add a row to the selection by index or by text in the given column.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `row_index` | `Optional[int]` | Row index | `None` |
| `column_index` | `Optional[int]` | Column index | `None` |
| `text_to_find` | `Optional[str]` | Text to find in the column | `None` |

Returns:

| Type | Description |
| --- | --- |
| `GridRow` | GridRow element |

Raises:

| Type | Description |
| --- | --- |
| `ValueError` | On invalid input combination |

### get\_row\_by\_index

```
get_row_by_index(row_index: int) -> GridRow
```

a row by index.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `row_index` | `int` | Row index | *required* |

Returns:

| Type | Description |
| --- | --- |
| `GridRow` | GridRow element |

### get\_row\_by\_value

```
get_row_by_value(column_index: int, value: str) -> GridRow
```

Get a row by text in the given column.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `column_index` | `int` | Column index | *required* |
| `value` | `str` | Value | *required* |

Returns:

| Type | Description |
| --- | --- |
| `GridRow` | GridRow element |

### get\_rows\_by\_value

```
get_rows_by_value(
    column_index: int, value: str, max_items: int = 0
) -> List[GridRow]
```

Get all rows where the value of the given column matches the given value.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `column_index` | `int` | The column index to check. | *required* |
| `value` | `str` | The value to check. | *required* |
| `max_items` | `int` | Maximum numbers of items to return, 0 for all, defaults to 0 | `0` |

Returns:

| Type | Description |
| --- | --- |
| `List[GridRow]` | List of found rows as GridRow elements. |

### remove\_from\_selection

```
remove_from_selection(
    row_index: int,
    column_index: None = None,
    text_to_find: None = None,
) -> "GridRow"
```

```
remove_from_selection(
    row_index: None = None,
    column_index: int = ...,
    text_to_find: str = ...,
) -> "GridRow"
```

```
remove_from_selection(
    row_index: Optional[int] = None,
    column_index: Optional[int] = None,
    text_to_find: Optional[str] = None,
) -> GridRow
```

Remove a row to the selection by index or by text in the given column.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `row_index` | `Optional[int]` | Row index | `None` |
| `column_index` | `Optional[int]` | Column index | `None` |
| `text_to_find` | `Optional[str]` | Text to find in the column | `None` |

Returns:

| Type | Description |
| --- | --- |
| `GridRow` | GridRow element |

Raises:

| Type | Description |
| --- | --- |
| `ValueError` | On invalid input combination |

### select

```
select(
    row_index: int,
    column_index: None = None,
    text_to_find: None = None,
) -> "GridRow"
```

```
select(
    row_index: None = None,
    column_index: int = ...,
    text_to_find: str = ...,
) -> "GridRow"
```

```
select(
    row_index: Optional[int] = None,
    column_index: Optional[int] = None,
    text_to_find: Optional[str] = None,
) -> GridRow
```

Select the first row by text in the given Row index or a combination of Column index along with text\_to\_find.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `row_index` | `Optional[int]` | Row index | `None` |
| `column_index` | `Optional[int]` | Column index | `None` |
| `text_to_find` | `Optional[str]` | Text to find in the column | `None` |

Returns:

| Type | Description |
| --- | --- |
| `GridRow` | GridRow element |

Raises:

| Type | Description |
| --- | --- |
| `ValueError` | On invalid input combination |
