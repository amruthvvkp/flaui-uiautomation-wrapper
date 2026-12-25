# Cache Request

> [!WARNING]
>
> **Set the mode to `Full` if you use the elements afterwards**
>
> As in C\#, a new `CacheRequest` returns elements that hold only the cached data. Using one after the request ends, or reading a property you did not add, raises `SystemException`. UIA2 says the element "contains only cached data", but UIA3 only reports `E_FAIL`. To keep a live reference:
>
> ```
> from flaui.core.definitions import AutomationElementMode
>
> cache_request.automation_element_mode = AutomationElementMode.Full
> ```

## flaui.core.cache\_request.CacheRequest

```
CacheRequest(raw_cache_request: Optional[Any] = None)
```

Python wrapper for FlaUI.Core.CacheRequest.

As in C\#, a new request has :attr:`automation_element_mode` set to `AutomationElementMode.None_`. Elements found with it hold only the cached data: reading anything else, or using the element after the request ends, raises. Set the mode to `AutomationElementMode.Full` to keep them usable.

Initialize CacheRequest.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `raw_cache_request` | `Optional[Any]` | A C\# `CacheRequest` to wrap; `None` constructs a new one. | `None` |

### automation\_element\_mode

```
automation_element_mode: AutomationElementMode
```

Get or set the automation element mode.

Returns:

| Type | Description |
| --- | --- |
| `AutomationElementMode` | The current :class:`~flaui.core.definitions.AutomationElementMode`. |

### patterns

```
patterns: List[PatternId]
```

Get the patterns that will be cached.

Returns:

| Type | Description |
| --- | --- |
| `List[PatternId]` | The registered patterns as :class:`~flaui.core.identifiers.PatternId` wrappers. |

### properties

```
properties: List[PropertyId]
```

Get the properties that will be cached.

Returns:

| Type | Description |
| --- | --- |
| `List[PropertyId]` | The registered properties as :class:`~flaui.core.identifiers.PropertyId` wrappers. |

### tree\_filter

```
tree_filter: PropertyCondition
```

Get or set the tree filter.

Returns:

| Type | Description |
| --- | --- |
| `PropertyCondition` | The filter as a Python condition (:class:`~flaui.core.condition_factory.TrueCondition`, :class:`~flaui.core.condition_factory.AndCondition`, ... as appropriate). |

### tree\_scope

```
tree_scope: TreeScope
```

Get or set the tree scope.

Returns:

| Type | Description |
| --- | --- |
| `TreeScope` | The current :class:`~flaui.core.definitions.TreeScope`. |

### activate

```
activate() -> Any
```

Activate the cache request. Returns a context manager/disposable.

### add

```
add(identifier: Union[PatternId, PropertyId, Any]) -> None
```

Add a pattern or property to the cache request (C\# `CacheRequest.Add`).

C\# overloads `Add` for `PatternId` and `PropertyId`; this method accepts either, as the Python :class:`~flaui.core.identifiers.PatternId` / :class:`~flaui.core.identifiers.PropertyId` wrappers or as the raw C\# identifiers (e.g. `automation.cs_automation.PropertyLibrary.Element.Name`).

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `identifier` | `Union[PatternId, PropertyId, Any]` | The pattern or property identifier to cache. | *required* |

### add\_pattern

```
add_pattern(pattern: Union[PatternId, Any]) -> None
```

Add a pattern to the cache request.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `pattern` | `Union[PatternId, Any]` | The pattern identifier, wrapped or raw C\#. | *required* |

### add\_property

```
add_property(property_: Union[PropertyId, Any]) -> None
```

Add a property to the cache request.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `property_` | `Union[PropertyId, Any]` | The property identifier, wrapped or raw C\#. | *required* |

### current

```
current() -> Optional[CacheRequest]
```

Get the current active CacheRequest, if any.

### force\_no\_cache

```
force_no_cache() -> Generator[None, None, None]
```

Force no cache for the duration of a `with` block (C\# `CacheRequest.ForceNoCache`).

### is\_caching\_active

```
is_caching_active() -> bool
```

Check if caching is currently active.

### pop

```
pop() -> None
```

Pop the top CacheRequest from the stack.

### push

```
push(cache_request: 'CacheRequest') -> None
```

Push a CacheRequest onto the stack.
