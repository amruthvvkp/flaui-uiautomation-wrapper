# ProgressBar

## flaui.core.automation\_elements.ProgressBar

Bases: `AutomationElement`

Class to interact with a progressbar element

### is\_read\_only

```
is_read_only: bool
```

Whether the progress bar value is read-only, read through the RangeValue pattern.

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if the value is read-only, else False |

### large\_change

```
large_change: float
```

The value of a large change, read through the RangeValue pattern (matches :attr:`Slider.large_change`).

Returns:

| Type | Description |
| --- | --- |
| `float` | Large change |

### maximum

```
maximum: float
```

Gets the maximum value.

Returns:

| Type | Description |
| --- | --- |
| `float` | Value |

### minimum

```
minimum: float
```

Gets the minimum value.

Returns:

| Type | Description |
| --- | --- |
| `float` | Value |

### range\_value\_pattern

```
range_value_pattern: RangeValuePattern
```

Return the RangeValue pattern backing this progress bar (C\# `ProgressBar.RangeValuePattern`).

Returns:

| Type | Description |
| --- | --- |
| `RangeValuePattern` | The wrapped :class:`~flaui.core.patterns.range_value_pattern.RangeValuePattern`. |

### small\_change

```
small_change: float
```

The value of a small change, read through the RangeValue pattern (matches :attr:`Slider.small_change`).

Returns:

| Type | Description |
| --- | --- |
| `float` | Small change |

### value

```
value: float
```

Gets the current value.

Returns:

| Type | Description |
| --- | --- |
| `float` | Value |
