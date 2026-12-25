# TextBox

## flaui.core.automation\_elements.TextBox

Bases: `AutomationElement`

Class to interact with a textbox element.

### is\_read\_only

```
is_read_only: bool
```

Gets if the element is read only or not.

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if element is read only else False |

### text

```
text: str
```

Gets the text of the element.

Returns:

| Type | Description |
| --- | --- |
| `str` | Element text |

### enter

```
enter(
    value: str,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Simulate typing in text. This is slower than setting Text but raises more events.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `str` | Value to enter in the element | *required* |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |
