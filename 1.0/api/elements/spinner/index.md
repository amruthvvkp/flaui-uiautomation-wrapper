# Spinner

> [!WARNING]
>
> **WinForms NumericUpDown can be missing from the tree**
>
> On some Windows 11 builds the WinForms `NumericUpDown` never shows up in the automation tree, even though the controls around it do. Focusing or clicking it doesn't help, because there is no element to find. Upstream FlaUI notes the same Windows/.NET bug ([\#74](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/issues/74>)). WPF spinners work normally.
>
> If you do find it, locate it by control type plus name: its automation id is not stable.

## flaui.core.automation\_elements.Spinner

Bases: `AutomationElement`

Class to interact with a WinForms spinner element

### is\_only\_value

```
is_only_value: bool
```

Flag which indicates if the Slider supports range values (min-\>max) or only values (0-100). Only values are for example used when combining UIA3 and WinForms applications.

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if only value else False |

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

### value

```
value: float
```

Gets the current value.

Returns:

| Type | Description |
| --- | --- |
| `float` | Value of the element |

### decrease\_button

```
decrease_button() -> Button
```

The button element used to perform a large decrement.

Returns:

| Type | Description |
| --- | --- |
| `Button` | Button element |

### decrement

```
decrement() -> None
```

Performs a decrement.

### increase\_button

```
increase_button() -> Button
```

The button element used to perform a large increment.

Returns:

| Type | Description |
| --- | --- |
| `Button` | Button element |

### increment

```
increment() -> None
```

Performs a increment.
