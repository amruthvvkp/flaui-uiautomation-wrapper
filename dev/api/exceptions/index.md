# Exceptions

## flaui.lib.exceptions

This module contains the set of custom FlaUI's exceptions.

The Python exceptions mirror the C\# `FlaUI.Core.Exceptions` inheritance tree so that `except` clauses behave the same way they do in FlaUI:

.. code-block:: text

```
Exception
└── FlaUIException
    ├── ElementNotAvailableException
    ├── ElementNotEnabledException
    ├── ElementNotFound                 (Python-only convenience)
    ├── MethodNotSupportedException
    ├── NoClickablePointException
    ├── NotSupportedByFrameworkException
    ├── ProxyAssemblyNotLoadedException
    ├── NotCachedException
    │   ├── PatternNotCachedException    (carries ``pattern_id`` / ``pattern``)
    │   └── PropertyNotCachedException   (carries ``property_id`` / ``property``)
    └── NotSupportedException
        ├── PatternNotSupportedException  (carries ``pattern_id`` / ``pattern``)
        └── PropertyNotSupportedException (carries ``property_id`` / ``property``)
```

`SystemException` is intentionally kept outside the `FlaUIException` tree: it wraps a raw `System.Exception` that is not a FlaUI error, so `except FlaUIException` should not catch it.

### ElementNotAvailableException

```
ElementNotAvailableException(
    message: str = "Element not available",
)
```

Bases: `FlaUIException`

Python equivalent of C\# `ElementNotAvailableException` (the element is no longer available).

Initialise the exception.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `message` | `str` | Human-readable error description. | `'Element not available'` |

### ElementNotEnabledException

```
ElementNotEnabledException(
    message: str = "Element not enabled",
)
```

Bases: `FlaUIException`

Python equivalent of C\# `ElementNotEnabledException` (the element is disabled).

Initialise the exception.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `message` | `str` | Human-readable error description. | `'Element not enabled'` |

### ElementNotFound

```
ElementNotFound(message: str = 'Element not found')
```

Bases: `FlaUIException`

Raised when an automation element cannot be found (Python-only convenience, no C\# equivalent).

Initialise the exception.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `message` | `str` | Human-readable error description. | `'Element not found'` |

### FlaUIException

```
FlaUIException(message: str = 'FlaUI exception')
```

Bases: `Exception`

Base exception for all FlaUI errors (mirrors C\# `FlaUI.Core.Exceptions.FlaUIException`).

Store the message and initialise the base `Exception`.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `message` | `str` | Human-readable error description. | `'FlaUI exception'` |

### MethodNotSupportedException

```
MethodNotSupportedException(
    message: str = "Method not supported",
)
```

Bases: `FlaUIException`

Python equivalent of C\# `MethodNotSupportedException` (the method is not supported).

Initialise the exception.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `message` | `str` | Human-readable error description. | `'Method not supported'` |

### NoClickablePointException

```
NoClickablePointException(
    message: str = "No clickable point",
)
```

Bases: `FlaUIException`

Python equivalent of C\# `NoClickablePointException` (no clickable point was found).

Initialise the exception.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `message` | `str` | Human-readable error description. | `'No clickable point'` |

### NotCachedException

```
NotCachedException(message: str = 'Not cached')
```

Bases: `FlaUIException`

Python equivalent of C\# `NotCachedException` (requested data was not in the cache).

Initialise the exception.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `message` | `str` | Human-readable error description. | `'Not cached'` |

### NotSupportedByFrameworkException

```
NotSupportedByFrameworkException(
    message: str = "Not supported by framework",
)
```

Bases: `FlaUIException`

Python equivalent of C\# `NotSupportedByFrameworkException` (unsupported by the chosen UIA framework).

Initialise the exception.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `message` | `str` | Human-readable error description. | `'Not supported by framework'` |

### NotSupportedException

```
NotSupportedException(message: str = 'Not supported')
```

Bases: `FlaUIException`

Python equivalent of C\# `NotSupportedException` (the requested feature is not supported).

Initialise the exception.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `message` | `str` | Human-readable error description. | `'Not supported'` |

### PatternNotCachedException

```
PatternNotCachedException(
    message: str = "The requested pattern is not cached",
    pattern_id: Optional[Any] = None,
)
```

Bases: `NotCachedException`

Python equivalent of C\# `PatternNotCachedException`; carries the offending `pattern_id`.

Initialise the exception.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `message` | `str` | Human-readable error description. | `'The requested pattern is not cached'` |
| `pattern_id` | `Optional[Any]` | The C\# `PatternId` that is not cached, when known. | `None` |

#### pattern

```
pattern: Optional[PatternId]
```

Return the offending pattern as a :class:`~flaui.core.identifiers.PatternId` (C\# `.Pattern`).

Returns:

| Type | Description |
| --- | --- |
| `Optional[PatternId]` | The wrapped pattern identifier, or `None` when it is unknown. |

### PatternNotSupportedException

```
PatternNotSupportedException(
    message: str = "The requested pattern is not supported",
    pattern_id: Optional[Any] = None,
)
```

Bases: `NotSupportedException`

Python equivalent of C\# `PatternNotSupportedException`; carries the offending `pattern_id`.

Initialise the exception.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `message` | `str` | Human-readable error description. | `'The requested pattern is not supported'` |
| `pattern_id` | `Optional[Any]` | The C\# `PatternId` that is not supported, when known. | `None` |

#### pattern

```
pattern: Optional[PatternId]
```

Return the offending pattern as a :class:`~flaui.core.identifiers.PatternId` (C\# `.Pattern`).

Returns:

| Type | Description |
| --- | --- |
| `Optional[PatternId]` | The wrapped pattern identifier, or `None` when it is unknown. |

### PropertyNotCachedException

```
PropertyNotCachedException(
    message: str = "The requested property is not cached",
    property_id: Optional[Any] = None,
)
```

Bases: `NotCachedException`

Python equivalent of C\# `PropertyNotCachedException`; carries the offending `property_id`.

Initialise the exception.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `message` | `str` | Human-readable error description. | `'The requested property is not cached'` |
| `property_id` | `Optional[Any]` | The C\# `PropertyId` that is not cached, when known. | `None` |

#### property

```
property: Optional[PropertyId]
```

Return the offending property as a :class:`~flaui.core.identifiers.PropertyId` (C\# `.Property`).

Returns:

| Type | Description |
| --- | --- |
| `Optional[PropertyId]` | The wrapped property identifier, or `None` when it is unknown. |

### PropertyNotSupportedException

```
PropertyNotSupportedException(
    message: str = "The requested property is not supported",
    property_id: Optional[Any] = None,
)
```

Bases: `NotSupportedException`

Python equivalent of C\# `PropertyNotSupportedException`; carries the offending `property_id`.

Initialise the exception.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `message` | `str` | Human-readable error description. | `'The requested property is not supported'` |
| `property_id` | `Optional[Any]` | The C\# `PropertyId` that is not supported, when known. | `None` |

#### property

```
property: Optional[PropertyId]
```

Return the offending property as a :class:`~flaui.core.identifiers.PropertyId` (C\# `.Property`).

Returns:

| Type | Description |
| --- | --- |
| `Optional[PropertyId]` | The wrapped property identifier, or `None` when it is unknown. |

### ProxyAssemblyNotLoadedException

```
ProxyAssemblyNotLoadedException(
    message: str = "Proxy assembly not loaded",
)
```

Bases: `FlaUIException`

Python equivalent of C\# `ProxyAssemblyNotLoadedException` (the UIA proxy assembly is missing).

Initialise the exception.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `message` | `str` | Human-readable error description. | `'Proxy assembly not loaded'` |

### SystemException

```
SystemException(message: str = 'System exception')
```

Bases: `Exception`

Wraps a raw C\# `System.Exception` that is not a FlaUI error (kept outside the `FlaUIException` tree).

Initialise the exception.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `message` | `str` | Human-readable error description. | `'System exception'` |

### handle\_csharp\_exceptions

```
handle_csharp_exceptions(func: _F) -> _F
```

Wrap a function so C\# FlaUI exceptions are re-raised as their Python equivalents.

The C\# exception text is preserved in the re-raised message, and the offending `PropertyId`/`PatternId` is forwarded to `property_id`/`pattern_id` where available. `except` clauses are ordered most-derived first so subclasses are not swallowed by their base.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `func` | `_F` | The function to wrap. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `_F` | The wrapped function. |

Raises:

| Type | Description |
| --- | --- |
| `PropertyNotSupportedException` | When the C\# call raises `PropertyNotSupportedException`. |
| `PatternNotSupportedException` | When the C\# call raises `PatternNotSupportedException`. |
| `NotSupportedException` | When the C\# call raises `NotSupportedException`. |
| `PropertyNotCachedException` | When the C\# call raises `PropertyNotCachedException`. |
| `PatternNotCachedException` | When the C\# call raises `PatternNotCachedException`. |
| `NotCachedException` | When the C\# call raises `NotCachedException`. |
| `NotSupportedByFrameworkException` | When the C\# call raises `NotSupportedByFrameworkException`. |
| `ProxyAssemblyNotLoadedException` | When the C\# call raises `ProxyAssemblyNotLoadedException`. |
| `NoClickablePointException` | When the C\# call raises `NoClickablePointException`. |
| `MethodNotSupportedException` | When the C\# call raises `MethodNotSupportedException`. |
| `ElementNotEnabledException` | When the C\# call raises `ElementNotEnabledException`. |
| `ElementNotAvailableException` | When the C\# call raises `ElementNotAvailableException`. |
| `FlaUIException` | When the C\# call raises any other `FlaUIException`. |
| `SystemException` | When the C\# call raises a non-FlaUI `System.Exception`. |

### translate\_exceptions

```
translate_exceptions(
    arg: Union[Callable[..., Any], str, None] = None,
) -> Any
```

Translate C\# FlaUI exceptions into their Python equivalents (decorator or context manager).

This is the Pythonic, user-facing entry point. It supports three forms:

.. code-block:: python

```
# 1. Bare decorator
@translate_exceptions
def do_thing(): ...

# 2. Decorator with a context label
@translate_exceptions("clicking the button")
def click(): ...

# 3. Context manager around an arbitrary block of interop code
with translate_exceptions("reading the value"):
    value = element.raw_element.Value
```

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `arg` | `Union[Callable[..., Any], str, None]` | When used as a bare decorator this is the wrapped function; when used as a context manager (or parametrized decorator) this is an optional human-readable context label. | `None` |

Returns:

| Type | Description |
| --- | --- |
| `Any` | The wrapped function (bare-decorator form) or a context manager that doubles as a parametrized decorator. |
