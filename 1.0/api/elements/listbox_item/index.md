# ListBoxItem

## flaui.core.automation\_elements.ListBoxItem

Bases: `AutomationElement`, `SelectionItemAutomationElement`

Class to interact with a list box item element

### is\_checked

```
is_checked: bool
```

Gets if the listbox item is checked, if checking is supported

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if checked, else False |

### text

```
text: str
```

Gets the text of the element.

Returns:

| Type | Description |
| --- | --- |
| `str` | Element text |

### scroll\_into\_view

```
scroll_into_view() -> ListBoxItem
```

Scrolls the element into view.

Returns:

| Type | Description |
| --- | --- |
| `ListBoxItem` | ListBoxItem element |
