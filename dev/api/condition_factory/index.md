# Condition Factory

## flaui.core.condition\_factory.ConditionFactory

Bases: `BaseModel`

ConditionFactory wraps a ConditionFactory object from FlaUI.Core.Conditions module. This class provides methods to create PropertyConditions based on automation id, control type, class name, name, and text.

### by\_automation\_id

```
by_automation_id(
    automation_id: str,
    condition_flags_property_condition_flags: PropertyConditionFlags = None_,
) -> PropertyCondition
```

Creates a condition to search by an automation id.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `automation_id` | `str` | Automation ID | *required* |
| `condition_flags_property_condition_flags` | `PropertyConditionFlags` | Contains values used in creating property conditions, defaults to PropertyConditionFlags.none | `None_` |

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | Property Condition |

### by\_class\_name

```
by_class_name(
    class_name: Union[str, KnownClassNames],
    condition_flags_property_condition_flags: PropertyConditionFlags = None_,
) -> PropertyCondition
```

Creates a condition to search by a class name.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `class_name` | `Union[str, KnownClassNames]` | Class Name | *required* |
| `condition_flags_property_condition_flags` | `PropertyConditionFlags` | Contains values used in creating property conditions, defaults to PropertyConditionFlags.none | `None_` |

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | Property Condition |

### by\_control\_type

```
by_control_type(
    control_type: ControlType,
) -> PropertyCondition
```

Creates a condition to search by a ControlType.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `control_type` | `ControlType` | Types of controls in Microsoft UI Automation. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | Property Condition |

### by\_framework\_id

```
by_framework_id(
    framework_id: str,
    condition_flags_property_condition_flags: PropertyConditionFlags = None_,
) -> PropertyCondition
```

Creates a condition to search by a Framework Id.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `framework_id` | `str` | Framework ID | *required* |
| `condition_flags_property_condition_flags` | `PropertyConditionFlags` | Contains values used in creating property conditions, defaults to PropertyConditionFlags.none | `None_` |

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | Property Condition |

### by\_framework\_type

```
by_framework_type(
    framework_type: FrameworkType,
) -> PropertyCondition
```

Creates a condition to search by a Framework Type.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `framework_type` | `FrameworkType` | Framework Type | *required* |

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | Property Condition |

### by\_help\_text

```
by_help_text(
    help_text: str,
    condition_flags_property_condition_flags: PropertyConditionFlags = None_,
) -> PropertyCondition
```

Creates a condition to search by a help text.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `help_text` | `str` | Help text | *required* |
| `condition_flags_property_condition_flags` | `PropertyConditionFlags` | Contains values used in creating property conditions, defaults to PropertyConditionFlags.none | `None_` |

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | Property Condition |

### by\_localized\_control\_type

```
by_localized_control_type(
    localized_control_type: str,
    condition_flags_property_condition_flags: PropertyConditionFlags = None_,
) -> PropertyCondition
```

Creates a condition to search by a localized control type.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `localized_control_type` | `str` | Localized Control Type | *required* |
| `condition_flags_property_condition_flags` | `PropertyConditionFlags` | Contains values used in creating property conditions, defaults to PropertyConditionFlags.none | `None_` |

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | Property Condition |

### by\_name

```
by_name(
    name: str,
    condition_flags_property_condition_flags: PropertyConditionFlags = None_,
) -> PropertyCondition
```

Creates a condition to search by a name.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `name` | `str` | Name | *required* |
| `condition_flags_property_condition_flags` | `PropertyConditionFlags` | Contains values used in creating property conditions, defaults to PropertyConditionFlags.none | `None_` |

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | Property Condition |

### by\_process\_id

```
by_process_id(process_id: int) -> PropertyCondition
```

Creates a condition to search by a process id.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `process_id` | `int` | Process ID | *required* |

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | Property Condition |

### by\_text

```
by_text(
    text: str,
    condition_flags_property_condition_flags: PropertyConditionFlags = None_,
) -> PropertyCondition
```

Creates a condition to search by a text.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `text` | `str` | Text value | *required* |
| `condition_flags_property_condition_flags` | `PropertyConditionFlags` | Contains values used in creating property conditions, defaults to PropertyConditionFlags.none | `None_` |

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | Property Condition |

### by\_value

```
by_value(
    value: str,
    condition_flags_property_condition_flags: PropertyConditionFlags = None_,
) -> PropertyCondition
```

Creates a condition to search by a value.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `str` | Value | *required* |
| `condition_flags_property_condition_flags` | `PropertyConditionFlags` | Contains values used in creating property conditions, defaults to PropertyConditionFlags.none | `None_` |

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | Property Condition |

### false\_condition

```
false_condition() -> FalseCondition
```

Return a condition that matches no element (C\# `FalseCondition.Default`).

Useful as the neutral start when building a condition up with `|`.

Returns:

| Type | Description |
| --- | --- |
| `FalseCondition` | A :class:`FalseCondition`. |

### grid

```
grid() -> PropertyCondition
```

Searches for a DataGrid/List.

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | Property Condition |

### horizontal\_scroll\_bar

```
horizontal_scroll_bar() -> PropertyCondition
```

Searches for a horizontal scrollbar.

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | Property Condition |

### menu

```
menu() -> PropertyCondition
```

Searches for a Menu/MenuBar.

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | Property Condition |

### true\_condition

```
true_condition() -> TrueCondition
```

Return a condition that matches every element (C\# `TrueCondition.Default`).

Useful as the neutral start when building a condition up with `&`.

Returns:

| Type | Description |
| --- | --- |
| `TrueCondition` | A :class:`TrueCondition`. |

### vertical\_scroll\_bar

```
vertical_scroll_bar() -> PropertyCondition
```

Searches for a vertical scrollbar.

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | Property Condition |

## Conditions

Every condition supports `&`, `|` and `~` (or `and_()`, `or_()`, `not_()`). See [Combining conditions](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/advanced/index.md#combining-conditions>).

## flaui.core.condition\_factory.ConditionBase

Bases: `BaseModel`

Base for every search condition; mirrors `FlaUI.Core.Conditions.ConditionBase`.

Combine conditions with the methods or the operators::

```
ok_button = cf.by_name("OK") & cf.by_control_type(ControlType.Button)
either = cf.by_automation_id("a") | cf.by_automation_id("b")
not_ok = ~cf.by_name("OK")
```

### \_\_and\_\_

```
__and__(other: ConditionLike) -> AndCondition
```

Return `self & other`; see :meth:`and_`.

### \_\_invert\_\_

```
__invert__() -> NotCondition
```

Return `~self`; see :meth:`not_`.

### \_\_or\_\_

```
__or__(other: ConditionLike) -> OrCondition
```

Return `self | other`; see :meth:`or_`.

### \_\_rand\_\_

```
__rand__(other: ConditionLike) -> AndCondition
```

Return `other & self` when `other` is a raw C\# condition.

### \_\_ror\_\_

```
__ror__(other: ConditionLike) -> OrCondition
```

Return `other | self` when `other` is a raw C\# condition.

### \_\_str\_\_

```
__str__() -> str
```

Return the C\# text form of the condition; see :meth:`to_string`.

### and\_

```
and_(new_condition: ConditionLike) -> AndCondition
```

Combine this condition with another using "and" (C\# `ConditionBase.And`).

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `new_condition` | `ConditionLike` | Condition to combine with; a wrapper or a raw C\# condition. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `AndCondition` | An :class:`AndCondition` that matches when both conditions match. |

### equals

```
equals(value: ConditionLike) -> bool
```

Compare this condition to another (C\# `Equals`).

C\# compares property conditions by property, value and flags, but compares `And`/`Or`/ `Not` conditions by reference. To compare two combined conditions by content, compare `str(a) == str(b)`.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `ConditionLike` | Condition to compare; a wrapper or a raw C\# condition. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `bool` | True when both conditions are equal. |

### not\_

```
not_() -> NotCondition
```

Negate this condition (C\# `ConditionBase.Not`).

Returns:

| Type | Description |
| --- | --- |
| `NotCondition` | A :class:`NotCondition` that matches when this condition does not. |

### or\_

```
or_(new_condition: ConditionLike) -> OrCondition
```

Combine this condition with another using "or" (C\# `ConditionBase.Or`).

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `new_condition` | `ConditionLike` | Condition to combine with; a wrapper or a raw C\# condition. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `OrCondition` | An :class:`OrCondition` that matches when either condition matches. |

### to\_string

```
to_string() -> str
```

Render the condition as text (C\# `ToString`).

Returns:

| Type | Description |
| --- | --- |
| `str` | Text form of the condition, e.g. `(Name [#30005]: OK AND ControlType [#30003]: Button)`. |

## flaui.core.condition\_factory.PropertyCondition

Bases: `ConditionBase`

A condition that checks one property; mirrors `FlaUI.Core.Conditions.PropertyCondition`.

For backward compatibility every other condition wrapper derives from this class, so APIs typed as taking a `PropertyCondition` accept any condition. `property`, `value` and `property_condition_flags` are only meaningful on a real property condition.

### property

```
property: Any
```

The property that should be checked.

Returns:

| Type | Description |
| --- | --- |
| `Any` | Property |

### property\_condition\_flags

```
property_condition_flags: 'PropertyConditionFlags'
```

Optional flags that are used when checking the property.

Returns:

| Type | Description |
| --- | --- |
| `'PropertyConditionFlags'` | Property Condition Flags |

### value

```
value: Union[str, Any]
```

The value that is used for checking.

Returns:

| Type | Description |
| --- | --- |
| `Union[str, Any]` | Value |

## flaui.core.condition\_factory.AndCondition

Bases: `JunctionConditionBase`

A condition that matches when all its conditions match; mirrors `AndCondition`.

## flaui.core.condition\_factory.OrCondition

Bases: `JunctionConditionBase`

A condition that matches when any of its conditions match; mirrors `OrCondition`.

## flaui.core.condition\_factory.JunctionConditionBase

Bases: `PropertyCondition`

Base for conditions that join several conditions; mirrors `JunctionConditionBase`.

### child\_count

```
child_count: int
```

Return how many conditions this junction joins.

Returns:

| Type | Description |
| --- | --- |
| `int` | Number of joined conditions. |

### conditions

```
conditions: List[PropertyCondition]
```

Return the joined conditions.

Returns:

| Type | Description |
| --- | --- |
| `List[PropertyCondition]` | The conditions, each wrapped in its matching Python class. |

## flaui.core.condition\_factory.NotCondition

Bases: `PropertyCondition`

A condition that negates another; mirrors `FlaUI.Core.Conditions.NotCondition`.

### condition

```
condition: PropertyCondition
```

Return the negated condition.

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | The inner condition, wrapped in its matching Python class. |

## flaui.core.condition\_factory.BoolCondition

Bases: `PropertyCondition`

A condition that is always true or always false; mirrors `FlaUI.Core.Conditions.BoolCondition`.

### boolean\_value

```
boolean_value: bool
```

Return the fixed result of this condition.

Returns:

| Type | Description |
| --- | --- |
| `bool` | True for a :class:`TrueCondition`, False for a :class:`FalseCondition`. |

## flaui.core.condition\_factory.TrueCondition

Bases: `BoolCondition`

A condition that matches every element; mirrors `FlaUI.Core.Conditions.TrueCondition`.

### default

```
default() -> TrueCondition
```

Return the shared true condition (C\# `TrueCondition.Default`).

Returns:

| Type | Description |
| --- | --- |
| `TrueCondition` | A :class:`TrueCondition`. |

## flaui.core.condition\_factory.FalseCondition

Bases: `BoolCondition`

A condition that matches no element; mirrors `FlaUI.Core.Conditions.FalseCondition`.

### default

```
default() -> FalseCondition
```

Return the shared false condition (C\# `FalseCondition.Default`).

Returns:

| Type | Description |
| --- | --- |
| `FalseCondition` | A :class:`FalseCondition`. |

## flaui.core.condition\_factory.wrap\_condition

```
wrap_condition(cs_condition: Any) -> PropertyCondition
```

Wrap a raw C\# condition in the matching Python class.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `cs_condition` | `Any` | A C\# `FlaUI.Core.Conditions.ConditionBase` instance. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | A :class:`TrueCondition`, :class:`FalseCondition`, :class:`AndCondition`, :class:`OrCondition`, :class:`NotCondition` or :class:`PropertyCondition`. |
