# XPath Navigator

Wraps the C\# `AutomationElementXPathNavigator` for manual XPath-based navigation of the UI Automation tree. For most use cases prefer [`find_first_by_x_path`](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/automation_element/index.md>) / `find_all_by_x_path`; obtain a navigator with `element.get_x_path_navigator()`.

## flaui.core.xpath\_navigator.AutomationElementXPathNavigator

Bases: `BaseModel`

Wraps the C\# `AutomationElementXPathNavigator` for XPath-based tree navigation.

### current\_element

```
current_element: 'AutomationElement'
```

Return the element at the navigator's current position.

Returns:

| Type | Description |
| --- | --- |
| `'AutomationElement'` | The current :class:`~flaui.core.automation_elements.AutomationElement`. |

### has\_attributes

```
has_attributes: bool
```

Return whether the current node has attributes (`True` on element nodes).

Returns:

| Type | Description |
| --- | --- |
| `bool` | `True` when the current node is an element, `False` when positioned on an attribute. |

### is\_empty\_element

```
is_empty_element: bool
```

Return whether the current node is an empty element (always `False` for UIA elements).

Returns:

| Type | Description |
| --- | --- |
| `bool` | The C\# `IsEmptyElement` flag. |

### local\_name

```
local_name: str
```

Return the local name of the current node; equal to :attr:`name` since the tree has no namespaces.

Returns:

| Type | Description |
| --- | --- |
| `str` | The node's local name. |

### name

```
name: str
```

Return the name of the current node (its control type, or attribute name).

Returns:

| Type | Description |
| --- | --- |
| `str` | The node name. |

### node\_type

```
node_type: str
```

Return the XPath node type of the current node (e.g. `Root`, `Element`).

Returns:

| Type | Description |
| --- | --- |
| `str` | The node type as a string. |

### underlying\_object

```
underlying_object: 'AutomationElement'
```

Return the element at the current position (C\# `UnderlyingObject`; same as :attr:`current_element`).

Returns:

| Type | Description |
| --- | --- |
| `'AutomationElement'` | The current :class:`~flaui.core.automation_elements.AutomationElement`. |

### value

```
value: str
```

Return the string value of the current node.

Returns:

| Type | Description |
| --- | --- |
| `str` | The node value. |

### clone

```
clone() -> 'AutomationElementXPathNavigator'
```

Return an independent copy of this navigator at the same position.

Returns:

| Type | Description |
| --- | --- |
| `'AutomationElementXPathNavigator'` | A cloned navigator. |

### from\_element

```
from_element(
    element: "AutomationElement",
) -> "AutomationElementXPathNavigator"
```

Create a navigator rooted at the given element.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `element` | `'AutomationElement'` | The element to use as the navigation root. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `'AutomationElementXPathNavigator'` | A new :class:`AutomationElementXPathNavigator`. |

### get\_attribute

```
get_attribute(name: str) -> Optional[str]
```

Return the value of a named attribute on the current element.

Supported attribute names mirror the C\# navigator: `AutomationId`, `Name`, `ClassName`, `HelpText`, `IsPassword`, `FullDescription`, `ItemType`, `AcceleratorKey`, `AccessKey`, `IsEnabled`, `IsOffscreen`, `ProcessId`.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `name` | `str` | The attribute name. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Optional[str]` | The attribute value, or an empty string when unset. |

### is\_same\_position

```
is_same_position(
    other: "AutomationElementXPathNavigator",
) -> bool
```

Return whether this navigator is at the same position as another.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `other` | `'AutomationElementXPathNavigator'` | The navigator to compare against. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `bool` | `True` when both point at the same element (and attribute, if any). |

### move\_to

```
move_to(other: 'AutomationElementXPathNavigator') -> bool
```

Move to the same position as another navigator over the same tree.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `other` | `'AutomationElementXPathNavigator'` | The navigator whose position to copy. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `bool` | `True` if moved, `False` if `other` is not an :class:`AutomationElementXPathNavigator`. |

### move\_to\_attribute

```
move_to_attribute(
    local_name: str, namespace_uri: str = ""
) -> bool
```

Move to the named attribute of the current element.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `local_name` | `str` | The attribute name (see :meth:`get_attribute` for the supported names). | *required* |
| `namespace_uri` | `str` | The attribute namespace; the UIA tree uses none, so keep the default. | `''` |

Returns:

| Type | Description |
| --- | --- |
| `bool` | `True` if moved, `False` if the attribute does not exist. |

### move\_to\_first\_attribute

```
move_to_first_attribute() -> bool
```

Move to the first attribute of the current element.

While on an attribute, :attr:`name` is the attribute name and :attr:`value` its value; call :meth:`move_to_parent` to return to the element.

Returns:

| Type | Description |
| --- | --- |
| `bool` | `True` if moved, `False` if already on an attribute. |

### move\_to\_first\_child

```
move_to_first_child() -> bool
```

Move to the first child of the current element.

Returns:

| Type | Description |
| --- | --- |
| `bool` | `True` if moved, `False` if there is no child. |

### move\_to\_next

```
move_to_next() -> bool
```

Move to the next sibling of the current element.

Returns:

| Type | Description |
| --- | --- |
| `bool` | `True` if moved, `False` if there is no next sibling. |

### move\_to\_next\_attribute

```
move_to_next_attribute() -> bool
```

Move to the next attribute of the current element.

Returns:

| Type | Description |
| --- | --- |
| `bool` | `True` if moved, `False` when on the last attribute or not on an attribute. |

### move\_to\_parent

```
move_to_parent() -> bool
```

Move to the parent of the current element.

Returns:

| Type | Description |
| --- | --- |
| `bool` | `True` if moved, `False` if already at the root. |

### move\_to\_previous

```
move_to_previous() -> bool
```

Move to the previous sibling of the current element.

Returns:

| Type | Description |
| --- | --- |
| `bool` | `True` if moved, `False` if there is no previous sibling. |

### move\_to\_root

```
move_to_root() -> None
```

Move the navigator to the root element.
