# Keyboard

## flaui.core.input.Keyboard

Simulates Key input, wrapper over Keyboard class in FlaUI.Core.Input namespace

### press

```
press(virtual_key: VirtualKeyShort) -> None
```

Presses the given key.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `virtual_key` | `VirtualKeyShort` | Virtual key | *required* |

### press\_scan\_code

```
press_scan_code(
    scan_code: int, is_extended_key: bool
) -> None
```

Presses the given scan-code.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `scan_code` | `int` | Scan code | *required* |
| `is_extended_key` | `bool` | Is Extended Key | *required* |

### press\_virtual\_key\_code

```
press_virtual_key_code(virtual_keycode: int) -> None
```

Presses the given virtual key-code.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `virtual_keycode` | `int` | Virtual key-code | *required* |

### pressing

```
pressing(
    virtual_keys: List[VirtualKeyShort],
) -> PressedKeys
```

Hold the given keys down until the returned handle is released.

Use it as a context manager so the keys are released even if the block raises::

```
with Keyboard.pressing([VirtualKeyShort.CONTROL]):
    Keyboard.type_key(VirtualKeyShort.KEY_A)  # Ctrl+A
```

Mirrors C\# `Keyboard.Pressing`, which returns an `IDisposable`.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `virtual_keys` | `List[VirtualKeyShort]` | Keys to hold down, pressed in order (released in reverse order). | *required* |

Returns:

| Type | Description |
| --- | --- |
| `PressedKeys` | A handle that releases the keys on `release()` or when the `with` block exits. |

### release

```
release(virtual_key: VirtualKeyShort) -> None
```

Releases the given key

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `virtual_key` | `VirtualKeyShort` | Virtual Key | *required* |

### release\_scan\_code

```
release_scan_code(
    scan_code: int, is_extended_key: bool
) -> None
```

Releases the given scan-code.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `scan_code` | `int` | Scan code | *required* |
| `is_extended_key` | `bool` | Is Extended Key | *required* |

### release\_virtual\_key\_code

```
release_virtual_key_code(virtual_keycode: int) -> None
```

Releases the given virtual key-code.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `virtual_keycode` | `int` | Virtual key-code | *required* |

### type

```
type(text: Union[str, List[VirtualKeyShort]]) -> None
```

Types the given character.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `text` | `Union[str, List[VirtualKeyShort]]` | Text/Charecters/VirtualKeyShort key to enter | *required* |

### type\_key

```
type_key(virtual_key: VirtualKeyShort) -> None
```

Types a single virtual key (press and release).

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `virtual_key` | `VirtualKeyShort` | VirtualKeyShort key to type | *required* |

### type\_scan\_code

```
type_scan_code(
    scan_code: int, is_extended_key: bool
) -> None
```

Types the given scan-code.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `scan_code` | `int` | Scan code | *required* |
| `is_extended_key` | `bool` | Is Extended Key | *required* |

### type\_simultaneously

```
type_simultaneously(text: List[VirtualKeyShort]) -> None
```

Types the given keys simultaneously (starting with the first).

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `text` | `List[VirtualKeyShort]` | VirtualKeyShort key to enter | *required* |

### type\_virtual\_key\_code

```
type_virtual_key_code(virtual_keycode: int) -> None
```

Types the given virtual key-code.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `virtual_keycode` | `int` | Virtual key-code | *required* |
