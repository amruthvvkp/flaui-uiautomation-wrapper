# ScrollBar

Horizontal and vertical scroll-bar elements. Both expose the shared RangeValue properties from `ScrollBarBase` plus directional scroll methods. Obtain them via `element.as_horizontal_scroll_bar()` / `element.as_vertical_scroll_bar()`.

## flaui.core.automation\_elements.ScrollBarBase

Bases: `AutomationElement`

Base class for scroll bar elements, exposing the shared RangeValue properties.

### is\_read\_only

```
is_read_only: bool
```

Whether the scroll bar value is read-only.

Returns:

| Type | Description |
| --- | --- |
| `bool` | `True` if read-only, else `False`. |

### large\_change

```
large_change: float
```

The value of a large change (page scroll).

Returns:

| Type | Description |
| --- | --- |
| `float` | Large change value. |

### maximum\_value

```
maximum_value: float
```

The maximum scroll value.

Returns:

| Type | Description |
| --- | --- |
| `float` | Maximum value. |

### minimum\_value

```
minimum_value: float
```

The minimum scroll value.

Returns:

| Type | Description |
| --- | --- |
| `float` | Minimum value. |

### small\_change

```
small_change: float
```

The value of a small change (line scroll).

Returns:

| Type | Description |
| --- | --- |
| `float` | Small change value. |

### value

```
value: float
```

The current scroll value.

Returns:

| Type | Description |
| --- | --- |
| `float` | Current value. |

## flaui.core.automation\_elements.HorizontalScrollBar

Bases: `ScrollBarBase`

Class to interact with a horizontal scroll bar element.

### scroll\_left

```
scroll_left() -> None
```

Scroll left by a small amount (line).

### scroll\_left\_large

```
scroll_left_large() -> None
```

Scroll left by a large amount (page).

### scroll\_right

```
scroll_right() -> None
```

Scroll right by a small amount (line).

### scroll\_right\_large

```
scroll_right_large() -> None
```

Scroll right by a large amount (page).

## flaui.core.automation\_elements.VerticalScrollBar

Bases: `ScrollBarBase`

Class to interact with a vertical scroll bar element.

### scroll\_down

```
scroll_down() -> None
```

Scroll down by a small amount (line).

### scroll\_down\_large

```
scroll_down_large() -> None
```

Scroll down by a large amount (page).

### scroll\_up

```
scroll_up() -> None
```

Scroll up by a small amount (line).

### scroll\_up\_large

```
scroll_up_large() -> None
```

Scroll up by a large amount (page).
