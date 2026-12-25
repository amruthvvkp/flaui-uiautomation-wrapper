# DataGridView

## flaui.core.automation\_elements.DataGridView

Bases: `AutomationElement`

Class to interact with a WinForms DataGridView

### has\_add\_row

```
has_add_row: bool
```

Flag to indicate if the grid has the "Add New Item" row or not. /// This needs to be set as FlaUI cannot find out if this is the case or not.

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if has Add row, else False |

### header

```
header: DataGridViewHeader
```

Gets the header element or null if the header is disabled.

Returns:

| Type | Description |
| --- | --- |
| `DataGridViewHeader` | DataGridViewHeader element if header element exists, else None |

### rows

```
rows: List[DataGridViewRow]
```

Gets all the data rows.

Returns:

| Type | Description |
| --- | --- |
| `List[DataGridViewRow]` | List of DatGridViewRow elements |
