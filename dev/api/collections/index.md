# Collections

## flaui.lib.collections

This module contains collections which can effective handle data transition between C\# and Python.

### TypeCast

A class that provides methods to convert C\# objects to Python objects

#### cs\_datetime

```
cs_datetime(value: date) -> DateTime
```

Parses Python date as C\# Datetime object

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `date` | Python date | *required* |

Returns:

| Type | Description |
| --- | --- |
| `DateTime` | Equivalent C\# `System.DateTime` |

#### cs\_timespan

```
cs_timespan(value: Any) -> Any
```

Converts a Python duration to a C\# TimeSpan object

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `Any` | Time in milliseconds (`int`/`float`), a :class:`datetime.timedelta`, or an existing C\# `TimeSpan` (returned unchanged). | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Any` | TimeSpan object from C\# System |

#### py\_dict

```
py_dict(raw: Any) -> Dict[Any, Any]
```

Converts C\# Dict to Python Dict

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `raw` | `Any` | Raw C\# Dict object | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Dict[Any, Any]` | Converted Python Dict object |

#### py\_list

```
py_list(raw: Any) -> List[Any]
```

Converts C\# Lists to Python lists

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `raw` | `Any` | Raw C\# list object | *required* |

Returns:

| Type | Description |
| --- | --- |
| `List[Any]` | Converted Python List object |

#### py\_timespan\_ms

```
py_timespan_ms(value: Any) -> Any
```

Converts a C\# TimeSpan to whole Python milliseconds

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `Any` | A C\# `System.TimeSpan` (`None` is passed through). | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Any` | The duration in milliseconds as an `int`. |
