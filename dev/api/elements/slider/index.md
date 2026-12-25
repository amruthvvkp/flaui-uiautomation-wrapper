# Slider

> [!WARNING]
>
> **WinForms with UIA3 uses percentages**
>
> In a UIA3-only process, a WinForms slider has no range, only a value from 0 to 100. On a slider that runs from 0 to 10, `slider.value = 7` means 7% and reads back as `0`; use `70` instead. `is_only_value` is `True` when this applies, so check it before setting a value:
>
> ```
> slider.value = 70 if slider.is_only_value else 7
> ```
>
> If the same process used UIA2 first, UIA3 can report the real range instead, so don't assume either scale.

## flaui.core.automation\_elements.Slider

Bases: `AutomationElement`

Class to interact with a slider element

### is\_only\_value

```
is_only_value: bool
```

Flag which indicates if the Slider supports range values (min-\>max) or only values (0-100). Only values are for example used when combining UIA3 and WinForms applications.

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if only value else False |

### large\_change

```
large_change: float
```

The value of a large change.

Returns:

| Type | Description |
| --- | --- |
| `float` | Large change |

### maximum

```
maximum: float
```

The maximum value.

Returns:

| Type | Description |
| --- | --- |
| `float` | Maximum value |

### minimum

```
minimum: float
```

The minimum value.

Returns:

| Type | Description |
| --- | --- |
| `float` | Minimum value |

### small\_change

```
small_change: float
```

The value of a small change.

Returns:

| Type | Description |
| --- | --- |
| `float` | Small change |

### thumb

```
thumb: Thumb
```

The element used to drag.

Returns:

| Type | Description |
| --- | --- |
| `Thumb` | Thumb element |

### value

```
value: float
```

Gets the current value.

Returns:

| Type | Description |
| --- | --- |
| `float` | Value of the element |

### large\_decrease\_button

```
large_decrease_button() -> Button
```

The button element used to perform a large decrement.

Returns:

| Type | Description |
| --- | --- |
| `Button` | Button element |

### large\_decrement

```
large_decrement() -> None
```

Performs a large decrement.

### large\_increase\_button

```
large_increase_button() -> Button
```

The button element used to perform a large increment.

Returns:

| Type | Description |
| --- | --- |
| `Button` | Button element |

### large\_increment

```
large_increment() -> None
```

Performs a large increment.

### small\_decrement

```
small_decrement() -> None
```

Performs a small decrement.

### small\_increment

```
small_increment() -> None
```

Performs a small increment.
