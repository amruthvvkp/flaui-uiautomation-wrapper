# Expectations

## flaui.core.expectations.expect

```
expect(
    element: "AutomationElement",
    timeout: int = DEFAULT_TIMEOUT_MS,
    interval: int = DEFAULT_INTERVAL_MS,
) -> ElementAssertions
```

Create a fluent, auto-waiting assertion for `element`.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `element` | `'AutomationElement'` | The element to assert on. | *required* |
| `timeout` | `int` | Default time to wait for each expectation, in milliseconds. | `DEFAULT_TIMEOUT_MS` |
| `interval` | `int` | Polling interval, in milliseconds. | `DEFAULT_INTERVAL_MS` |

Returns:

| Type | Description |
| --- | --- |
| `ElementAssertions` | An :class:`ElementAssertions` builder (use `.not_` for negation). |

## flaui.core.expectations.ElementAssertions

```
ElementAssertions(
    element: "AutomationElement",
    timeout: int = DEFAULT_TIMEOUT_MS,
    interval: int = DEFAULT_INTERVAL_MS,
    is_negated: bool = False,
)
```

Fluent expectation builder for a single :class:`AutomationElement`.

Each `to_*` matcher polls until the condition holds (or, after :attr:`not_`, until it no longer holds) and raises :class:`AssertionError` on timeout. Create instances via :func:`expect`.

Initialise the assertion wrapper.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `element` | `'AutomationElement'` | The element under assertion. | *required* |
| `timeout` | `int` | Maximum time to wait for the expectation, in milliseconds. | `DEFAULT_TIMEOUT_MS` |
| `interval` | `int` | Polling interval, in milliseconds. | `DEFAULT_INTERVAL_MS` |
| `is_negated` | `bool` | Whether matchers should assert the negated condition. | `False` |

### not\_

```
not_: 'ElementAssertions'
```

Return a negated view of these assertions.

Returns:

| Type | Description |
| --- | --- |
| `'ElementAssertions'` | A new :class:`ElementAssertions` whose matchers assert the opposite condition. |

### to\_be\_checked

```
to_be_checked(timeout: int | None = None) -> None
```

Assert the element's `is_checked` state is truthy.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `timeout` | `int \| None` | Optional per-call timeout override, in milliseconds. | `None` |

Raises:

| Type | Description |
| --- | --- |
| `AssertionError` | If the expectation is not met within the timeout. |

### to\_be\_enabled

```
to_be_enabled(timeout: int | None = None) -> None
```

Assert the element is enabled.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `timeout` | `int \| None` | Optional per-call timeout override, in milliseconds. | `None` |

Raises:

| Type | Description |
| --- | --- |
| `AssertionError` | If the expectation is not met within the timeout. |

### to\_be\_offscreen

```
to_be_offscreen(timeout: int | None = None) -> None
```

Assert the element is off-screen.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `timeout` | `int \| None` | Optional per-call timeout override, in milliseconds. | `None` |

Raises:

| Type | Description |
| --- | --- |
| `AssertionError` | If the expectation is not met within the timeout. |

### to\_be\_visible

```
to_be_visible(timeout: int | None = None) -> None
```

Assert the element is available and on-screen.

A control with its own window must also be shown by Windows: for WinForms controls on an unselected tab, UIA3 can keep reporting `is_offscreen` as `False`.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `timeout` | `int \| None` | Optional per-call timeout override, in milliseconds. | `None` |

Raises:

| Type | Description |
| --- | --- |
| `AssertionError` | If the expectation is not met within the timeout. |

### to\_have\_name

```
to_have_name(
    expected: str, timeout: int | None = None
) -> None
```

Assert the element's `name` equals `expected`.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `expected` | `str` | The expected name value. | *required* |
| `timeout` | `int \| None` | Optional per-call timeout override, in milliseconds. | `None` |

Raises:

| Type | Description |
| --- | --- |
| `AssertionError` | If the expectation is not met within the timeout. |

### to\_have\_text

```
to_have_text(
    expected: str, timeout: int | None = None
) -> None
```

Assert the element's `text` equals `expected`.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `expected` | `str` | The expected text value. | *required* |
| `timeout` | `int \| None` | Optional per-call timeout override, in milliseconds. | `None` |

Raises:

| Type | Description |
| --- | --- |
| `AssertionError` | If the expectation is not met within the timeout. |

### to\_have\_value

```
to_have_value(
    expected: Any, timeout: int | None = None
) -> None
```

Assert the element's `value` equals `expected`.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `expected` | `Any` | The expected value. | *required* |
| `timeout` | `int \| None` | Optional per-call timeout override, in milliseconds. | `None` |

Raises:

| Type | Description |
| --- | --- |
| `AssertionError` | If the expectation is not met within the timeout. |
