# Automation Element

> [!TIP]
>
> **Usage notes**
>
> - **`find_first_with_options` / `find_all_with_options` need UIA3.** UIA2 doesn't implement them, and FlaUI raises `NotSupportedByFrameworkException` ([\#80](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/issues/80>)).
> - **Search close to the target.** `find_first_child` on a nearby container is much cheaper than `find_first_descendant` from the window. See [Performance](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/performance/index.md>).

## flaui.core.automation\_elements.AutomationElement

Bases: `ElementBase`

UI element which can be used in automation

### automation

```
automation: AutomationBase
```

The current used automation object as a Python AutomationBase facade.

Returns:

| Type | Description |
| --- | --- |
| `AutomationBase` | Python UIA2Automation or UIA3Automation wrapper |

### item\_status

```
item_status: str
```

The item status of this element.

Returns:

| Type | Description |
| --- | --- |
| `str` | Item status value |

### as\_button

```
as_button() -> Button
```

Converts the element to a Button.

Returns:

| Type | Description |
| --- | --- |
| `Button` | Button element |

### as\_calendar

```
as_calendar() -> Calendar
```

Converts the element to a Calendar.

Returns:

| Type | Description |
| --- | --- |
| `Calendar` | Calendar element |

### as\_check\_box

```
as_check_box() -> CheckBox
```

Converts the element to a CheckBox.

Returns:

| Type | Description |
| --- | --- |
| `CheckBox` | CheckBox element |

### as\_combo\_box

```
as_combo_box() -> ComboBox
```

Converts the element to a ComboBox.

Returns:

| Type | Description |
| --- | --- |
| `ComboBox` | ComboBox element |

### as\_data\_grid\_view

```
as_data_grid_view() -> DataGridView
```

Converts the element to a DataGridView.

Returns:

| Type | Description |
| --- | --- |
| `DataGridView` | DataGridView element |

### as\_date\_time\_picker

```
as_date_time_picker() -> DateTimePicker
```

Converts the element to a DateTimePicker.

Returns:

| Type | Description |
| --- | --- |
| `DateTimePicker` | DateTimePicker element |

### as\_grid

```
as_grid() -> Grid
```

Converts the element to a Grid.

Returns:

| Type | Description |
| --- | --- |
| `Grid` | Grid element |

### as\_grid\_cell

```
as_grid_cell() -> GridCell
```

Converts the element to a GridCell.

Returns:

| Type | Description |
| --- | --- |
| `GridCell` | GridCell element |

### as\_grid\_header\_item

```
as_grid_header_item() -> GridHeaderItem
```

Converts the element to a GridHeaderItem.

Returns:

| Type | Description |
| --- | --- |
| `GridHeaderItem` | GridHeaderItem element |

### as\_grid\_row

```
as_grid_row() -> GridRow
```

Converts the element to a GridRow.

Returns:

| Type | Description |
| --- | --- |
| `GridRow` | GridRow element |

### as\_horizontal\_scroll\_bar

```
as_horizontal_scroll_bar() -> HorizontalScrollBar
```

Converts the element to a HorizontalScrollBar.

Returns:

| Type | Description |
| --- | --- |
| `HorizontalScrollBar` | HorizontalScrollBar element |

### as\_label

```
as_label() -> Label
```

Converts the element to a Label.

Returns:

| Type | Description |
| --- | --- |
| `Label` | Label element |

### as\_list\_box

```
as_list_box() -> ListBox
```

Converts the element to a ListBox.

Returns:

| Type | Description |
| --- | --- |
| `ListBox` | ListBox element |

### as\_list\_box\_item

```
as_list_box_item() -> ListBoxItem
```

Converts the element to a ListBoxItem.

Returns:

| Type | Description |
| --- | --- |
| `ListBoxItem` | ListBoxItem element |

### as\_menu

```
as_menu() -> Menu
```

Converts the element to a Menu.

Returns:

| Type | Description |
| --- | --- |
| `Menu` | Menu element |

### as\_menu\_item

```
as_menu_item() -> MenuItem
```

Converts the element to a MenuItem.

Returns:

| Type | Description |
| --- | --- |
| `MenuItem` | MenuItem element |

### as\_progress\_bar

```
as_progress_bar() -> ProgressBar
```

Converts the element to a ProgressBar.

Returns:

| Type | Description |
| --- | --- |
| `ProgressBar` | ProgressBar element |

### as\_radio\_button

```
as_radio_button() -> RadioButton
```

Converts the element to a RadioButton.

Returns:

| Type | Description |
| --- | --- |
| `RadioButton` | RadioButton element |

### as\_slider

```
as_slider() -> Slider
```

Converts the element to a Slider.

Returns:

| Type | Description |
| --- | --- |
| `Slider` | Slider element |

### as\_spinner

```
as_spinner() -> Spinner
```

Converts the element to a Spinner.

Returns:

| Type | Description |
| --- | --- |
| `Spinner` | Spinner element |

### as\_tab

```
as_tab() -> Tab
```

Converts the element to a Tab.

Returns:

| Type | Description |
| --- | --- |
| `Tab` | Tab element |

### as\_tab\_item

```
as_tab_item() -> TabItem
```

Converts the element to a TabItem.

Returns:

| Type | Description |
| --- | --- |
| `TabItem` | TabItem element |

### as\_text\_box

```
as_text_box() -> TextBox
```

Converts the element to a TextBox.

Returns:

| Type | Description |
| --- | --- |
| `TextBox` | TextBox element |

### as\_thumb

```
as_thumb() -> Thumb
```

Converts the element to a Thumb.

Returns:

| Type | Description |
| --- | --- |
| `Thumb` | Thumb element |

### as\_title\_bar

```
as_title_bar() -> TitleBar
```

Converts the element to a TitleBar.

Returns:

| Type | Description |
| --- | --- |
| `TitleBar` | TitleBar element |

### as\_toggle\_button

```
as_toggle_button() -> ToggleButton
```

Converts the element to a ToggleButton.

Returns:

| Type | Description |
| --- | --- |
| `ToggleButton` | ToggleButton element |

### as\_tree

```
as_tree() -> Tree
```

Converts the element to a Tree.

Returns:

| Type | Description |
| --- | --- |
| `Tree` | Tree element |

### as\_tree\_item

```
as_tree_item() -> TreeItem
```

Converts the element to a TreeItem.

Returns:

| Type | Description |
| --- | --- |
| `TreeItem` | TreeItem element |

### as\_vertical\_scroll\_bar

```
as_vertical_scroll_bar() -> VerticalScrollBar
```

Converts the element to a VerticalScrollBar.

Returns:

| Type | Description |
| --- | --- |
| `VerticalScrollBar` | VerticalScrollBar element |

### as\_window

```
as_window() -> Window
```

Converts the element to a Window.

Returns:

| Type | Description |
| --- | --- |
| `Window` | Window element |

### capture

```
capture() -> Any
```

Captures the object as screenshot in Bitmap format.

Returns:

| Type | Description |
| --- | --- |
| `Any` | Captured element image Bitmap object |

### capture\_to\_file

```
capture_to_file(file_path: str) -> None
```

Captures the object as screenshot directly into the given file.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `file_path` | `str` | The filepath where the screenshot should be saved. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `None` | None |

### click

```
click(
    move_mouse: bool = False,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Performs a left click on the element.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `move_mouse` | `bool` | Flag to indicate, if the mouse should move slowly(True) or instantly(False), defaults to False | `False` |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

### details

```
details() -> str
```

Return a multi-line text dump of this element's properties and supported patterns.

Delegates to :func:`flaui.core.debug.details` (`FlaUI.Core.Debug.Details`).

Returns:

| Type | Description |
| --- | --- |
| `str` | The details text. |

### double\_click

```
double_click(
    move_mouse: bool = False,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Performs a double left click on the element.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `move_mouse` | `bool` | Flag to indicate, if the mouse should move slowly(True) or instantly(False), defaults to False | `False` |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

### draw\_highlight

```
draw_highlight(
    color: ColorData = Red, duration: int = 2000
) -> None
```

Draw a highlight around the element with the given settings.

The call returns straight away; the frame disappears on its own after `duration`.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `color` | `ColorData` | Frame colour, defaults to `Color.Red`. | `Red` |
| `duration` | `int` | How long to show the frame, in **milliseconds**, defaults to 2000. | `2000` |

### equals

```
equals(another_element: AutomationElement) -> bool
```

Compares two elements.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `another_element` | `AutomationElement` | Another element | *required* |

Returns:

| Type | Description |
| --- | --- |
| `bool` | True/False |

### find\_all

```
find_all(
    tree_scope: TreeScope, condition: PropertyCondition
) -> AutomationElementCollection
```

Finds all children with the condition.

:aram tree\_scope: Treescope object

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `condition` | `PropertyCondition` | The search condition. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `AutomationElementCollection` | The found elements or an empty collection if no elements were found. |

### find\_all\_by\_x\_path

```
find_all_by_x_path(
    x_path: str,
) -> AutomationElementCollection
```

Finds all items which match the given xpath.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `x_path` | `str` | Element XPath | *required* |

Returns:

| Type | Description |
| --- | --- |
| `AutomationElementCollection` | The found elements or an empty collection if no elements were found. |

### find\_all\_children

```
find_all_children(
    condition: Optional[PropertyCondition] = None,
) -> AutomationElementCollection
```

Finds all children with the condition.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `condition` | `Optional[PropertyCondition]` | The search condition. | `None` |

Returns:

| Type | Description |
| --- | --- |
| `AutomationElementCollection` | The found elements or an empty collection if no elements were found. |

### find\_all\_descendants

```
find_all_descendants(
    condition: Optional[PropertyCondition] = None,
) -> AutomationElementCollection
```

Finds all descendants with the condition.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `condition` | `Optional[PropertyCondition]` | The search condition. | `None` |

Returns:

| Type | Description |
| --- | --- |
| `AutomationElementCollection` | The found elements or an empty collection if no elements were found. |

### find\_all\_nested

```
find_all_nested(
    condition: PropertyCondition,
) -> AutomationElementCollection
```

Finds all elements by iterating thru all conditions.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `condition` | `PropertyCondition` | The search condition. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `AutomationElementCollection` | The found elements or an empty collection if no elements were found. |

### find\_all\_with\_options

```
find_all_with_options(
    tree_scope: TreeScope,
    condition: PropertyCondition,
    traversal_options: TreeTraversalOptions,
    root: AutomationElement,
) -> AutomationElementCollection
```

Find all matching elements in the specified order.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `tree_scope` | `TreeScope` | A combination of values specifying the scope of the search. | *required* |
| `condition` | `PropertyCondition` | A condition that represents the criteria to match. | *required* |
| `traversal_options` | `TreeTraversalOptions` | Value specifying the tree navigation order. | *required* |
| `root` | `AutomationElement` | An element with which to begin the search. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `AutomationElementCollection` | The found elements or an empty collection if no elements were found. |

### find\_at

```
find_at(
    tree_scope: TreeScope,
    index: int,
    condition: PropertyCondition,
) -> AutomationElement
```

Finds the element with the given index with the given condition.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `tree_scope` | `TreeScope` | The scope to search. | *required* |
| `index` | `int` | The index of the element to return (0-based). | *required* |
| `condition` | `PropertyCondition` | The condition to use. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `AutomationElement` | The found element or null if no element was found. |

### find\_child\_at

```
find_child_at(
    index: int, condition: PropertyCondition
) -> AutomationElement
```

Finds the child at the given position with the condition.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `index` | `int` | The index of the child to find. | *required* |
| `condition` | `PropertyCondition` | The condition. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `AutomationElement` | The found element or null if no element was found. |

### find\_first

```
find_first(
    tree_scope: TreeScope, condition: PropertyCondition
) -> AutomationElement
```

Finds the first element in the given scope with the given condition.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `tree_scope` | `TreeScope` | The scope to search. | *required* |
| `condition` | `PropertyCondition` | The condition to use. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `AutomationElement` | The found element or null if no element was found. |

### find\_first\_by\_x\_path

```
find_first_by_x_path(x_path: str) -> AutomationElement
```

Finds for the first item which matches the given xpath.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `x_path` | `str` | XPath to the element | *required* |

Returns:

| Type | Description |
| --- | --- |
| `AutomationElement` | The found element or null if no element was found. |

### find\_first\_child

```
find_first_child(
    condition: Optional[PropertyCondition] = None,
) -> AutomationElement
```

Finds the first child.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `condition` | `Optional[PropertyCondition]` | The condition to use. | `None` |

Returns:

| Type | Description |
| --- | --- |
| `AutomationElement` | The found element or null if no element was found. |

### find\_first\_descendant

```
find_first_descendant(
    condition: Optional[PropertyCondition] = None,
) -> AutomationElement
```

Finds the first descendant.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `condition` | `Optional[PropertyCondition]` | The condition to use. | `None` |

Returns:

| Type | Description |
| --- | --- |
| `AutomationElement` | The found element or null if no element was found. |

### find\_first\_nested

```
find_first_nested(
    conditions: Union[
        PropertyCondition, List[PropertyCondition]
    ],
) -> AutomationElement
```

Finds the first element by iterating thru all conditions.

C\# signature: FindFirstNested(params ConditionBase\[\] nestedConditions) Iterates through children using each condition in sequence.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `conditions` | `Union[PropertyCondition, List[PropertyCondition]]` | Single condition or list of conditions to iterate through. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `AutomationElement` | The found element or null if no element was found. |

### find\_first\_with\_options

```
find_first_with_options(
    tree_scope: TreeScope,
    condition: PropertyCondition,
    traversal_options: TreeTraversalOptions,
    root: AutomationElement,
) -> AutomationElement
```

Find first matching element in the specified order.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `tree_scope` | `TreeScope` | A combination of values specifying the scope of the search. | *required* |
| `condition` | `PropertyCondition` | A condition that represents the criteria to match. | *required* |
| `traversal_options` | `TreeTraversalOptions` | Value specifying the tree navigation order. | *required* |
| `root` | `AutomationElement` | An element with which to begin the search. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `AutomationElement` | The found element or null if no element was found. |

### focus

```
focus() -> None
```

Sets the focus to a control. If the control is a window, brings it to the foreground

### focus\_native

```
focus_native() -> None
```

Sets the focus by using the Win32 SetFocus() method

### get\_clickable\_point

```
get_clickable_point() -> Point
```

Gets a clickable point of the element.

Returns:

| Type | Description |
| --- | --- |
| `Point` | Clickable point object |

### get\_current\_metadata\_value

```
get_current_metadata_value(
    property_id: Union[PropertyId, Any], meta_data_id: int
) -> Any
```

Gets metadata from the UI Automation element that indicates how the information should be interpreted.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `property_id` | `Union[PropertyId, Any]` | The property to retrieve (a :class:`~flaui.core.identifiers.PropertyId` or a raw C\# id). | *required* |
| `meta_data_id` | `int` | Specifies the type of metadata to retrieve. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Any` | The metadata. |

### get\_hash\_code

```
get_hash_code() -> int
```

Fetches the hash code of the current element

Returns:

| Type | Description |
| --- | --- |
| `int` | Hash code |

### get\_supported\_patterns

```
get_supported_patterns() -> List[PatternId]
```

Gets the available patterns for an element via properties.

Returns:

| Type | Description |
| --- | --- |
| `List[PatternId]` | Available patterns for an element via properties. |

### get\_supported\_patterns\_direct

```
get_supported_patterns_direct() -> List[PatternId]
```

Gets the available patterns for an element via UIA method. Does not work with cached elements and might be unreliable.

Returns:

| Type | Description |
| --- | --- |
| `List[PatternId]` | Available patterns |

### get\_supported\_properties\_direct

```
get_supported_properties_direct() -> List[PropertyId]
```

Gets the available properties for an element via UIA method. Does not work with cached elements and might be unreliable.

Returns:

| Type | Description |
| --- | --- |
| `List[PropertyId]` | Available properties |

### get\_x\_path\_navigator

```
get_x_path_navigator() -> 'AutomationElementXPathNavigator'
```

Return an XPath navigator rooted at this element for manual UIA-tree navigation.

For most use cases prefer :meth:`find_first_by_x_path` / :meth:`find_all_by_x_path`; this exposes the underlying navigator for advanced traversal.

Returns:

| Type | Description |
| --- | --- |
| `'AutomationElementXPathNavigator'` | An :class:`~flaui.core.xpath_navigator.AutomationElementXPathNavigator`. |

### get\_xpath\_to\_element

```
get_xpath_to_element(
    root_element: Optional[AutomationElement] = None,
) -> str
```

Return an XPath to this element from the desktop, or from `root_element`.

Delegates to :func:`flaui.core.debug.get_xpath_to_element` (`FlaUI.Core.Debug`), which leaves out the step for the root's direct child. Pass the desktop to get a path relative to the top-level window.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `root_element` | `Optional[AutomationElement]` | An ancestor to stop at; the desktop when omitted. | `None` |

Returns:

| Type | Description |
| --- | --- |
| `str` | The XPath. |

### is\_pattern\_supported

```
is_pattern_supported(
    pattern_id: Union[PatternId, Any],
) -> bool
```

Checks if the given pattern is available for the element via properties.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `pattern_id` | `Union[PatternId, Any]` | Pattern | *required* |

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if supported else False |

### is\_pattern\_supported\_direct

```
is_pattern_supported_direct(
    pattern_id: Union[PatternId, Any],
) -> bool
```

Checks if the given pattern is available for the element via UIA method. Does not work with cached elements and might be unreliable.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `pattern_id` | `Union[PatternId, Any]` | Pattern ID | *required* |

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if supported else False |

### is\_property\_supported\_direct

```
is_property_supported_direct(
    property_id: Union[PropertyId, Any],
) -> bool
```

Method to check if the element supports the given property via UIA method. Does not work with cached elements and might be unreliable.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `property_id` | `Union[PropertyId, Any]` | Property to check | *required* |

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if supported else False |

### register\_active\_text\_position\_changed\_event

```
register_active_text_position_changed_event(
    tree_scope: TreeScope,
    action: Callable[["AutomationElement", Any], None],
) -> "EventRegistration"
```

Register an active-text-position-changed event handler.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `tree_scope` | `TreeScope` | The tree scope to listen on. | *required* |
| `action` | `Callable[['AutomationElement', Any], None]` | Callback `(element, text_range) -> None` invoked when the event fires. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `'EventRegistration'` | An :class:`~flaui.core.event_handlers.EventRegistration` handle. |

### register\_automation\_event

```
register_automation_event(
    event: Union[EventId, Any],
    tree_scope: TreeScope,
    action: Callable[["AutomationElement", EventId], None],
) -> "EventRegistration"
```

Register an automation event handler.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `event` | `Union[EventId, Any]` | The event to listen for (an `EventId` wrapper or a raw C\# `EventId`). | *required* |
| `tree_scope` | `TreeScope` | The tree scope to listen on. | *required* |
| `action` | `Callable[['AutomationElement', EventId], None]` | Callback `(element, event_id) -> None` invoked when the event fires; `event_id` is an :class:`~flaui.core.identifiers.EventId`. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `'EventRegistration'` | An :class:`~flaui.core.event_handlers.EventRegistration` handle. |

### register\_notification\_event

```
register_notification_event(
    tree_scope: TreeScope,
    action: Callable[
        [
            "AutomationElement",
            NotificationKind,
            NotificationProcessing,
            str,
            str,
        ],
        None,
    ],
) -> "EventRegistration"
```

Register a notification event handler.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `tree_scope` | `TreeScope` | The tree scope to listen on. | *required* |
| `action` | `Callable[['AutomationElement', NotificationKind, NotificationProcessing, str, str], None]` | Callback `(element, notification_kind, notification_processing, display_string, activity_id) -> None` invoked when the event fires; the kind and processing arrive as :class:`~flaui.core.definitions.NotificationKind` / :class:`~flaui.core.definitions.NotificationProcessing`. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `'EventRegistration'` | An :class:`~flaui.core.event_handlers.EventRegistration` handle. |

### register\_property\_changed\_event

```
register_property_changed_event(
    tree_scope: TreeScope,
    action: Callable[
        ["AutomationElement", PropertyId, Any], None
    ],
    properties: List[Union[PropertyId, Any]],
) -> "EventRegistration"
```

Register a property-changed event handler for the given properties.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `tree_scope` | `TreeScope` | The tree scope to listen on. | *required* |
| `action` | `Callable[['AutomationElement', PropertyId, Any], None]` | Callback `(element, property_id, new_value) -> None` invoked on change; `property_id` is a :class:`~flaui.core.identifiers.PropertyId`. | *required* |
| `properties` | `List[Union[PropertyId, Any]]` | Properties to watch (`PropertyId` wrappers or raw C\# `PropertyId`). | *required* |

Returns:

| Type | Description |
| --- | --- |
| `'EventRegistration'` | An :class:`~flaui.core.event_handlers.EventRegistration` handle. |

### register\_structure\_changed\_event

```
register_structure_changed_event(
    tree_scope: TreeScope,
    action: Callable[
        [
            "AutomationElement",
            StructureChangeType,
            List[int],
        ],
        None,
    ],
) -> "EventRegistration"
```

Register a structure-changed event handler.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `tree_scope` | `TreeScope` | The tree scope to listen on. | *required* |
| `action` | `Callable[['AutomationElement', StructureChangeType, List[int]], None]` | Callback `(element, change_type, runtime_id) -> None` invoked on change; `change_type` is a :class:`~flaui.core.definitions.StructureChangeType`. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `'EventRegistration'` | An :class:`~flaui.core.event_handlers.EventRegistration` handle. |

### register\_text\_edit\_text\_changed\_event\_handler

```
register_text_edit_text_changed_event_handler(
    tree_scope: TreeScope,
    text_edit_change_type: TextEditChangeType,
    action: Callable[
        [
            "AutomationElement",
            TextEditChangeType,
            List[str],
        ],
        None,
    ],
) -> "EventRegistration"
```

Register a text-edit text-changed event handler.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `tree_scope` | `TreeScope` | The tree scope to listen on. | *required* |
| `text_edit_change_type` | `TextEditChangeType` | The :class:`~flaui.core.definitions.TextEditChangeType` to listen for (a raw C\# value is also accepted). | *required* |
| `action` | `Callable[['AutomationElement', TextEditChangeType, List[str]], None]` | Callback `(element, change_type, event_strings) -> None` invoked on change; `change_type` is a :class:`~flaui.core.definitions.TextEditChangeType`. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `'EventRegistration'` | An :class:`~flaui.core.event_handlers.EventRegistration` handle. |

### right\_click

```
right_click(
    move_mouse: bool = False,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Performs a right click on the element.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `move_mouse` | `bool` | Flag to indicate, if the mouse should move slowly (true) or instantly (false)., defaults to False | `False` |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

### right\_double\_click

```
right_double_click(
    move_mouse: bool = False,
    post_wait: Optional[
        Union[bool, float, Callable[[], None]]
    ] = None,
) -> None
```

Performs a double right click on the element.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `move_mouse` | `bool` | Flag to indicate, if the mouse should move slowly (true) or instantly (false)., defaults to False | `False` |
| `post_wait` | `Optional[Union[bool, float, Callable[[], None]]]` | Optional wait after operation. True=100ms, float=custom seconds, callable=custom function | `None` |

### set\_focus

```
set_focus() -> None
```

Sets the focus to a control. If the control is a window, brings it to the foreground

### set\_foreground

```
set_foreground() -> None
```

Brings a window to the foreground

### to\_string

```
to_string() -> str
```

Overrides the string representation of the element with something useful.

Returns:

| Type | Description |
| --- | --- |
| `str` | String object |

### try\_get\_clickable\_point

```
try_get_clickable_point() -> Tuple[bool, Point]
```

Tries to get a clickable point of the element.

Returns:

| Type | Description |
| --- | --- |
| `Tuple[bool, Point]` | Tuple\[flag, Point\] - True if a point was found, false otherwise; The clickable point or null, if no point was found |
