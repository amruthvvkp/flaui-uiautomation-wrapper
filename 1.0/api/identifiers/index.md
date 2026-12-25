# Identifiers

Thin Python wrappers around the C\# `FlaUI.Core.Identifiers` types. They expose the native `id`/`name`, compare by id, and read availability metadata, while the ids themselves come straight from the C\# registry (no re-registration, no drift).

## flaui.core.identifiers

Python wrappers for FlaUI C\# automation identifiers.

These thin wrappers expose the C\# `FlaUI.Core.Identifiers` types (`PropertyId`, `EventId`, `PatternId`, `TextAttributeId`) with Pythonic `id`/`name` access, value-equality by id, and a readable `repr`. The ids are sourced from the C\# registry, so there is no risk of drift.

### EventId

Bases: `IdentifierBase`

Python wrapper around a C\# `EventId` (identifies an automation event).

### IdentifierBase

Bases: `BaseModel`

Thin Python wrapper around a C\# FlaUI identifier.

The wrapper holds the underlying C\# identifier instance and exposes its native `Id` and `Name` Pythonically. Equality and hashing are based on the id, mirroring the C\# behaviour, so wrapped identifiers can be compared and used as dictionary keys. The wrapper deliberately does not re-register identifiers in Python: the ids come straight from the C\# registry to avoid drift.

#### id

```
id: int
```

Return the native identifier id.

Returns:

| Type | Description |
| --- | --- |
| `int` | The integer id assigned by the UI Automation framework. |

#### name

```
name: str
```

Return the readable identifier name.

Returns:

| Type | Description |
| --- | --- |
| `str` | The human-readable identifier name. |

#### \_\_eq\_\_

```
__eq__(other: object) -> bool
```

Return whether two identifiers share the same id (mirrors C\# `IEquatable`).

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `other` | `object` | The object to compare against. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `bool` | `True` when both are identifiers with the same id. |

#### \_\_hash\_\_

```
__hash__() -> int
```

Hash by id, matching C\# `GetHashCode`.

Returns:

| Type | Description |
| --- | --- |
| `int` | The identifier id used as the hash. |

#### \_\_repr\_\_

```
__repr__() -> str
```

Return `'Name [#Id]'` like the C\# `ToString()`.

Returns:

| Type | Description |
| --- | --- |
| `str` | A readable representation of the identifier. |

#### validate\_raw

```
validate_raw(v: Any, info: ValidationInfo) -> Any
```

Reject a missing C\# identifier reference.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `v` | `Any` | The candidate C\# identifier. | *required* |
| `info` | `ValidationInfo` | Pydantic validation context. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Any` | The validated C\# identifier. |

Raises:

| Type | Description |
| --- | --- |
| `ValueError` | If the identifier reference is `None`. |

### PatternId

Bases: `IdentifierBase`

Python wrapper around a C\# `PatternId` (identifies an automation pattern).

#### availability\_property

```
availability_property: Optional[PropertyId]
```

Return the property indicating whether the pattern is available, if any.

Returns:

| Type | Description |
| --- | --- |
| `Optional[PropertyId]` | A :class:`PropertyId` wrapping the C\# availability property, or `None` when the pattern declares no availability property. |

### PropertyId

Bases: `IdentifierBase`

Python wrapper around a C\# `PropertyId` (identifies an automation property).

#### get\_condition

```
get_condition(value: Any) -> PropertyCondition
```

Build a property condition matching this property against `value` (C\# `PropertyId.GetCondition`).

Python enums (e.g. :class:`~flaui.core.definitions.ControlType`) are unwrapped to their C\# value, so `property_id.get_condition(ControlType.Button)` works like the C\# call.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `Any` | The value the property must equal. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | A :class:`~flaui.core.condition_factory.PropertyCondition` usable with `find_*` methods. |

### TextAttributeId

Bases: `IdentifierBase`

Python wrapper around a C\# `TextAttributeId` (identifies a text-range attribute).
