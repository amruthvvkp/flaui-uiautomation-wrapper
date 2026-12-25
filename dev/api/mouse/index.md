# Mouse

> [!TIP]
>
> **Usage notes**
>
> - **Prefer patterns to clicks.** `invoke()`, `toggle()` and `select()` skip the mouse entirely, and are tens to hundreds of times faster than a click. See [Performance](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/performance/index.md>).
> - **Clicking the same spot twice in a row is slow on purpose.** FlaUI waits out the system double-click time (about 500 ms) so two single clicks aren't read as a double click. Clicks on different spots don't wait.
> - **Use `post_wait`** on mouse methods when the app needs a moment to react, instead of a separate sleep.

## flaui.core.input.Mouse

Mouse class to simulate mouse input, wrapper over Mouse class in FlaUI.Core.Input namespace

Movement speed is controlled by two class-level settings that map straight onto FlaUI's C\# `Mouse`: `Mouse.move_pixels_per_millisecond` (default 0.5; higher is faster) and `Mouse.move_pixels_per_step` (default 10).

### are\_buttons\_swapped

```
are_buttons_swapped() -> bool
```

Flag to indicate if the buttons are swapped (left-handed).

### click

```
click(
    point: Optional[Point] = None,
    mouse_button: MouseButton = Left,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Clicks the specified mouse button at the current location.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `point` | `Optional[Point]` | The position to move to before clicking. | `None` |
| `mouse_button` | `MouseButton` | The mouse button to click. Defaults to the left button, defaults to MouseButton.Left | `Left` |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

### double\_click

```
double_click(
    point: Optional[Point] = None,
    mouse_button: MouseButton = Left,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Double-Clicks the specified mouse button at the current location.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `point` | `Optional[Point]` | The position to move to before clicking. | `None` |
| `mouse_button` | `MouseButton` | The mouse button to click. Defaults to the left button, defaults to MouseButton.Left | `Left` |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

### down

```
down(
    mouse_button: MouseButton = Left,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Sends a mouse down command for the specified mouse button.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `mouse_button` | `MouseButton` | The mouse button to press, defaults to MouseButton.Left | `Left` |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

### drag

```
drag(
    starting_point: Point,
    ending_point: Optional[Point] = None,
    distance_x: Optional[int] = None,
    distance_y: Optional[int] = None,
    mouse_button: MouseButton = Left,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Drags the mouse from starting point to ending point or by distance.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `starting_point` | `Point` | Starting point of the drag | *required* |
| `ending_point` | `Optional[Point]` | Ending point of the drag (if using point-to-point drag) | `None` |
| `distance_x` | `Optional[int]` | The x distance to drag, + for right, - for left | `None` |
| `distance_y` | `Optional[int]` | The y distance to drag, + for right, - for left | `None` |
| `mouse_button` | `MouseButton` | The mouse button to use for dragging, defaults to MouseButton.Left | `Left` |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

### drag\_horizontally

```
drag_horizontally(
    starting_point: Point,
    distance: int,
    mouse_button: MouseButton = Left,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Drags the mouse horizontally.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `starting_point` | `Point` | Starting point of the drag | *required* |
| `distance` | `int` | The distance to drag, + for right, - for left | *required* |
| `mouse_button` | `MouseButton` | The mouse button to use for dragging, defaults to MouseButton.Left | `Left` |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

### drag\_vertically

```
drag_vertically(
    starting_point: Point,
    distance: int,
    mouse_button: MouseButton = Left,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Drags the mouse vertically.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `starting_point` | `Point` | Starting point of the drag | *required* |
| `distance` | `int` | The distance to drag, + for right, - for left | *required* |
| `mouse_button` | `MouseButton` | The mouse button to use for dragging, defaults to MouseButton.Left | `Left` |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

### horizontal\_scroll

```
horizontal_scroll(
    lines: int,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Simulates horizontal scrolling of the mouse wheel left or right.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `lines` | `int` | Lines to scroll horizontally | *required* |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

### left\_click

```
left_click(
    point: Optional[Point],
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Performs a left click.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `point` | `Optional[Point]` | The position to move before clicking. | *required* |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

### left\_double\_click

```
left_double_click(
    point: Optional[Point],
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Performs a left double click.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `point` | `Optional[Point]` | The position to move before clicking. | *required* |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

### move\_by

```
move_by(
    delta_x: int,
    delta_y: int,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Moves the mouse by a given delta from the current position.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `delta_x` | `int` | The delta for the x-axis | *required* |
| `delta_y` | `int` | The delta for y-axis | *required* |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

### move\_to

```
move_to(
    new_x: Optional[int] = None,
    new_y: Optional[int] = None,
    new_position: Optional[Point] = None,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Moves the mouse to a new position.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `new_x` | `Optional[int]` | The new position on x-axis | `None` |
| `new_y` | `Optional[int]` | The new position on y-axis | `None` |
| `new_position` | `Optional[Point]` | The new position for the mouse. | `None` |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

### right\_click

```
right_click(
    point: Optional[Point],
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Performs a right click.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `point` | `Optional[Point]` | The position to move before clicking. | *required* |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

### right\_double\_click

```
right_double_click(
    point: Optional[Point],
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Performs a right double click.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `point` | `Optional[Point]` | The position to move before clicking. | *required* |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

### scroll

```
scroll(
    lines: int,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Simulates scrolling of the mouse wheel up or down.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `lines` | `int` | Lines to scroll | *required* |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

### up

```
up(
    mouse_button: MouseButton = Left,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Sends a mouse up command for the specified mouse button.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `mouse_button` | `MouseButton` | The mouse button to press, defaults to MouseButton.Left | `Left` |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |
