# Patterns

Python wrappers around the C\# `FlaUI.Core.Patterns` types. The `Patterns` facade (exposed as `element.patterns`) gives typed, snake\_case access to each UI Automation pattern, mirroring the C\# `element.Patterns.<Pattern>.Pattern` shape one-to-one:

```
# C#:  element.Patterns.Value.Pattern.Value.Value
element.patterns.value.pattern.value.value

# C#:  element.Patterns.Toggle.IsSupported
element.patterns.toggle.is_supported
```

Each pattern wraps a native C\# pattern object, always reachable via `raw_pattern` as an escape hatch for members that are not yet wrapped. Patterns are ported incrementally by family.

> [!NOTE]
>
> **Pattern parity**
>
> The wrapper covers **all 34 patterns** that FlaUI exposes through `FrameworkAutomationElementBase.IFrameworkPatterns` — full parity with the FlaUI C\# API. The Microsoft UIA `CustomNavigation` pattern is intentionally **not** included: FlaUI itself does not surface it (it lives only in the underlying `Interop.UIAutomationClient` COM layer), so wrapping it would break the 1:1-with-FlaUI mapping. It is tracked as a post-v1 wishlist item in [GH-121](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/issues/121>).

## flaui.core.patterns

Python wrappers for FlaUI C\# UI Automation patterns.

This package mirrors `FlaUI.Core.Patterns`. The :class:`~flaui.core.patterns.patterns.Patterns` facade (exposed as `element.patterns`) gives typed, snake\_case access to each pattern, matching the C\# `element.Patterns.<Pattern>.Pattern` shape. Each pattern wraps a native C\# pattern object reachable via :attr:`~flaui.core.patterns.pattern_base.PatternBase.raw_pattern`.

All UI Automation patterns from `FlaUI.Core.Patterns` are wrapped here.

### AnnotationPattern

Bases: `PatternBase`

Represents the UI Automation Annotation pattern for annotation elements (comments, etc.).

#### annotation\_type

```
annotation_type: AutomationProperty
```

Return the annotation type identifier.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` whose value is a :class:`~flaui.core.definitions.AnnotationType`. |

#### annotation\_type\_name

```
annotation_type_name: AutomationProperty
```

Return the localized annotation type name.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the type name. |

#### author

```
author: AutomationProperty
```

Return the author of the annotation.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the author. |

#### date\_time

```
date_time: AutomationProperty
```

Return the date and time the annotation was created.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the date/time string. |

#### target

```
target: AutomationProperty
```

Return the element the annotation targets.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the target element. |

### AutomationPattern

Bases: `BaseModel`, `Generic[TPattern]`

Provides access to a single pattern on an element, mirroring C\# `IAutomationPattern<T>`.

#### is\_supported

```
is_supported: bool
```

Return whether the element supports this pattern.

Returns:

| Type | Description |
| --- | --- |
| `bool` | `True` if the pattern is supported, else `False`. |

#### pattern

```
pattern: TPattern
```

Return the wrapped pattern, raising if the pattern is not supported.

Returns:

| Type | Description |
| --- | --- |
| `TPattern` | The wrapped pattern instance. |

Raises:

| Type | Description |
| --- | --- |
| `PatternNotSupportedException` | If the element does not support the pattern. |

#### pattern\_or\_default

```
pattern_or_default: Optional[TPattern]
```

Return the wrapped pattern, or `None` if the pattern is not supported.

Returns:

| Type | Description |
| --- | --- |
| `Optional[TPattern]` | The wrapped pattern instance, or `None` when unsupported. |

#### try\_get\_pattern

```
try_get_pattern() -> Tuple[bool, Optional[TPattern]]
```

Try to get the wrapped pattern.

Returns:

| Type | Description |
| --- | --- |
| `Tuple[bool, Optional[TPattern]]` | A tuple `(supported, pattern_or_none)`. |

### DockPattern

Bases: `PatternBase`

Represents the UI Automation Dock pattern for controls docked within a docking container.

#### dock\_position

```
dock_position: AutomationProperty
```

Return the control's current dock position.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the `DockPosition` value. |

#### set\_dock\_position

```
set_dock_position(dock_position: DockPosition) -> None
```

Set the control's dock position.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `dock_position` | `DockPosition` | The desired dock position. | *required* |

### DragPattern

Bases: `PatternBase`

Represents the UI Automation Drag pattern for elements that can be dragged.

#### drop\_effect

```
drop_effect: AutomationProperty
```

Return a localized description of the drop effect when dragging.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the drop effect. |

#### drop\_effects

```
drop_effects: AutomationProperty
```

Return the full set of localized drop effect descriptions.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the drop effects. |

#### grabbed\_items

```
grabbed_items: AutomationProperty
```

Return the items being dragged together with this element.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the grabbed items. |

#### is\_grabbed

```
is_grabbed: AutomationProperty
```

Return whether the element is currently grabbed for dragging.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the grabbed flag. |

### DropTargetPattern

Bases: `PatternBase`

Represents the UI Automation DropTarget pattern for elements that accept drops.

#### drop\_target\_effect

```
drop_target_effect: AutomationProperty
```

Return a localized description of the effect when dropping onto this target.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the drop target effect. |

#### drop\_target\_effects

```
drop_target_effects: AutomationProperty
```

Return the full set of localized drop target effect descriptions.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the drop target effects. |

### ExpandCollapsePattern

Bases: `PatternBase`

Represents the UI Automation ExpandCollapse pattern for controls that expand and collapse.

#### expand\_collapse\_state

```
expand_collapse_state: AutomationProperty
```

Return the current expand/collapse state.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the `ExpandCollapseState` value. |

#### collapse

```
collapse() -> None
```

Collapse the control.

#### expand

```
expand() -> None
```

Expand the control.

### GridItemPattern

Bases: `PatternBase`

Represents the UI Automation GridItem pattern for a single cell within a grid.

#### column

```
column: AutomationProperty
```

Return the zero-based column index of the cell.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the column index. |

#### column\_span

```
column_span: AutomationProperty
```

Return the number of columns the cell spans.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the column span. |

#### containing\_grid

```
containing_grid: AutomationProperty
```

Return the grid that contains the cell.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the containing grid element. |

#### row

```
row: AutomationProperty
```

Return the zero-based row index of the cell.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the row index. |

#### row\_span

```
row_span: AutomationProperty
```

Return the number of rows the cell spans.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the row span. |

### GridPattern

Bases: `PatternBase`

Represents the UI Automation Grid pattern for controls arranged in a grid of cells.

#### column\_count

```
column_count: AutomationProperty
```

Return the number of columns in the grid.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the column count. |

#### row\_count

```
row_count: AutomationProperty
```

Return the number of rows in the grid.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the row count. |

#### get\_item

```
get_item(row: int, column: int) -> AutomationElement
```

Return the cell at the given zero-based row and column.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `row` | `int` | Zero-based row index. | *required* |
| `column` | `int` | Zero-based column index. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `AutomationElement` | The :class:`AutomationElement` at the requested cell. |

### InvokePattern

Bases: `PatternBase`

Represents the UI Automation Invoke pattern for controls that perform a single action.

#### invoke

```
invoke() -> None
```

Invoke the control (perform its primary action).

### ItemContainerPattern

Bases: `PatternBase`

Represents the UI Automation ItemContainer pattern for efficient item lookup in containers.

#### find\_item\_by\_property

```
find_item_by_property(
    start_after: Optional["AutomationElement"],
    property_id: Union[PropertyId, Any],
    value: Any,
) -> Optional["AutomationElement"]
```

Find an item by a property value, optionally starting after a given item.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `start_after` | `Optional['AutomationElement']` | The item to start searching after, or `None` to start at the beginning. | *required* |
| `property_id` | `Union[PropertyId, Any]` | The :class:`~flaui.core.identifiers.PropertyId` (or raw C\# id) to match, or `None` to find any next item. | *required* |
| `value` | `Any` | The property value to match (or `None`). | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Optional['AutomationElement']` | The matching :class:`~flaui.core.automation_elements.AutomationElement`, or `None`. |

### LegacyIAccessiblePattern

Bases: `PatternBase`

Represents the UI Automation LegacyIAccessible pattern bridging to MSAA `IAccessible`.

#### child\_id

```
child_id: AutomationProperty
```

Return the MSAA child id of the element.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the child id. |

#### default\_action

```
default_action: AutomationProperty
```

Return the element's default action description.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the default action. |

#### description

```
description: AutomationProperty
```

Return the element's description.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the description. |

#### help

```
help: AutomationProperty
```

Return the element's help text.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the help text. |

#### keyboard\_shortcut

```
keyboard_shortcut: AutomationProperty
```

Return the element's keyboard shortcut.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the keyboard shortcut. |

#### name

```
name: AutomationProperty
```

Return the element's MSAA name.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the name. |

#### role

```
role: AutomationProperty
```

Return the element's MSAA role.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the `AccessibilityRole` value. |

#### selection

```
selection: AutomationProperty
```

Return the selected child elements.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the selected elements. |

#### state

```
state: AutomationProperty
```

Return the element's MSAA state.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the `AccessibilityState` value. |

#### value

```
value: AutomationProperty
```

Return the element's MSAA value.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the value string. |

#### do\_default\_action

```
do_default_action() -> None
```

Perform the element's default action.

#### select

```
select(flags_select: int) -> None
```

Modify the selection using MSAA `SELFLAG` flags.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `flags_select` | `int` | The MSAA `SELFLAG` bitmask describing the selection change. | *required* |

#### set\_value

```
set_value(value: str) -> None
```

Set the element's value.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `str` | The value to set. | *required* |

### MultipleViewPattern

Bases: `PatternBase`

Represents the UI Automation MultipleView pattern for controls with several presentations.

#### current\_view

```
current_view: AutomationProperty
```

Return the identifier of the current view.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the current view id. |

#### supported\_views

```
supported_views: AutomationProperty
```

Return the identifiers of all supported views.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the supported view ids. |

#### get\_view\_name

```
get_view_name(view: int) -> str
```

Return the localized name of a view.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `view` | `int` | The view identifier. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `str` | The view's localized name. |

#### set\_current\_view

```
set_current_view(view: int) -> None
```

Switch the control to the given view.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `view` | `int` | The view identifier to switch to. | *required* |

### ObjectModelPattern

Bases: `PatternBase`

Represents the UI Automation ObjectModel pattern, exposing a control's underlying object model.

#### get\_underlying\_object\_model

```
get_underlying_object_model() -> Any
```

Return the control's underlying object model.

Returns:

| Type | Description |
| --- | --- |
| `Any` | The native object model (a COM/.NET object specific to the control). This is deliberately returned raw: its type is defined by the application, so there is no Python wrapper to convert it to. |

### PatternBase

Bases: `BaseModel`, `ABC`

Base model wrapping a native C\# FlaUI pattern object.

#### validate\_pattern\_exists

```
validate_pattern_exists(
    v: Any, info: ValidationInfo
) -> Any
```

Validate the native pattern object exists.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `v` | `Any` | Raw C\# pattern object. | *required* |
| `info` | `ValidationInfo` | Pydantic validation info. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Any` | The validated raw pattern object. |

Raises:

| Type | Description |
| --- | --- |
| `PatternNotSupportedException` | If the pattern object is `None`. |

### Patterns

Bases: `BaseModel`

Provides typed access to the UI Automation patterns of an element.

#### annotation

```
annotation: AutomationPattern[AnnotationPattern]
```

Access the Annotation pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[AnnotationPattern]` | The Annotation pattern accessor. |

#### dock

```
dock: AutomationPattern[DockPattern]
```

Access the Dock pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[DockPattern]` | The Dock pattern accessor. |

#### drag

```
drag: AutomationPattern[DragPattern]
```

Access the Drag pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[DragPattern]` | The Drag pattern accessor. |

#### drop\_target

```
drop_target: AutomationPattern[DropTargetPattern]
```

Access the DropTarget pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[DropTargetPattern]` | The DropTarget pattern accessor. |

#### expand\_collapse

```
expand_collapse: AutomationPattern[ExpandCollapsePattern]
```

Access the ExpandCollapse pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[ExpandCollapsePattern]` | The ExpandCollapse pattern accessor. |

#### grid

```
grid: AutomationPattern[GridPattern]
```

Access the Grid pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[GridPattern]` | The Grid pattern accessor. |

#### grid\_item

```
grid_item: AutomationPattern[GridItemPattern]
```

Access the GridItem pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[GridItemPattern]` | The GridItem pattern accessor. |

#### invoke

```
invoke: AutomationPattern[InvokePattern]
```

Access the Invoke pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[InvokePattern]` | The Invoke pattern accessor. |

#### item\_container

```
item_container: AutomationPattern[ItemContainerPattern]
```

Access the ItemContainer pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[ItemContainerPattern]` | The ItemContainer pattern accessor. |

#### legacy\_i\_accessible

```
legacy_i_accessible: AutomationPattern[
    LegacyIAccessiblePattern
]
```

Access the LegacyIAccessible pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[LegacyIAccessiblePattern]` | The LegacyIAccessible pattern accessor. |

#### multiple\_view

```
multiple_view: AutomationPattern[MultipleViewPattern]
```

Access the MultipleView pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[MultipleViewPattern]` | The MultipleView pattern accessor. |

#### object\_model

```
object_model: AutomationPattern[ObjectModelPattern]
```

Access the ObjectModel pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[ObjectModelPattern]` | The ObjectModel pattern accessor. |

#### range\_value

```
range_value: AutomationPattern[RangeValuePattern]
```

Access the RangeValue pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[RangeValuePattern]` | The RangeValue pattern accessor. |

#### scroll

```
scroll: AutomationPattern[ScrollPattern]
```

Access the Scroll pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[ScrollPattern]` | The Scroll pattern accessor. |

#### scroll\_item

```
scroll_item: AutomationPattern[ScrollItemPattern]
```

Access the ScrollItem pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[ScrollItemPattern]` | The ScrollItem pattern accessor. |

#### selection

```
selection: AutomationPattern[SelectionPattern]
```

Access the Selection pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[SelectionPattern]` | The Selection pattern accessor. |

#### selection2

```
selection2: AutomationPattern[Selection2Pattern]
```

Access the Selection2 pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[Selection2Pattern]` | The Selection2 pattern accessor. |

#### selection\_item

```
selection_item: AutomationPattern[SelectionItemPattern]
```

Access the SelectionItem pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[SelectionItemPattern]` | The SelectionItem pattern accessor. |

#### spreadsheet

```
spreadsheet: AutomationPattern[SpreadsheetPattern]
```

Access the Spreadsheet pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[SpreadsheetPattern]` | The Spreadsheet pattern accessor. |

#### spreadsheet\_item

```
spreadsheet_item: AutomationPattern[SpreadsheetItemPattern]
```

Access the SpreadsheetItem pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[SpreadsheetItemPattern]` | The SpreadsheetItem pattern accessor. |

#### styles

```
styles: AutomationPattern[StylesPattern]
```

Access the Styles pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[StylesPattern]` | The Styles pattern accessor. |

#### synchronized\_input

```
synchronized_input: AutomationPattern[
    SynchronizedInputPattern
]
```

Access the SynchronizedInput pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[SynchronizedInputPattern]` | The SynchronizedInput pattern accessor. |

#### table

```
table: AutomationPattern[TablePattern]
```

Access the Table pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[TablePattern]` | The Table pattern accessor. |

#### table\_item

```
table_item: AutomationPattern[TableItemPattern]
```

Access the TableItem pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[TableItemPattern]` | The TableItem pattern accessor. |

#### text

```
text: AutomationPattern[TextPattern]
```

Access the Text pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[TextPattern]` | The Text pattern accessor. |

#### text2

```
text2: AutomationPattern[Text2Pattern]
```

Access the Text2 pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[Text2Pattern]` | The Text2 pattern accessor. |

#### text\_child

```
text_child: AutomationPattern[TextChildPattern]
```

Access the TextChild pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[TextChildPattern]` | The TextChild pattern accessor. |

#### text\_edit

```
text_edit: AutomationPattern[TextEditPattern]
```

Access the TextEdit pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[TextEditPattern]` | The TextEdit pattern accessor. |

#### toggle

```
toggle: AutomationPattern[TogglePattern]
```

Access the Toggle pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[TogglePattern]` | The Toggle pattern accessor. |

#### transform

```
transform: AutomationPattern[TransformPattern]
```

Access the Transform pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[TransformPattern]` | The Transform pattern accessor. |

#### transform2

```
transform2: AutomationPattern[Transform2Pattern]
```

Access the Transform2 pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[Transform2Pattern]` | The Transform2 pattern accessor. |

#### value

```
value: AutomationPattern[ValuePattern]
```

Access the Value pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[ValuePattern]` | The Value pattern accessor. |

#### virtualized\_item

```
virtualized_item: AutomationPattern[VirtualizedItemPattern]
```

Access the VirtualizedItem pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[VirtualizedItemPattern]` | The VirtualizedItem pattern accessor. |

#### window

```
window: AutomationPattern[WindowPattern]
```

Access the Window pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationPattern[WindowPattern]` | The Window pattern accessor. |

### RangeValuePattern

Bases: `PatternBase`

Represents the UI Automation RangeValue pattern for controls with a numeric range (e.g. sliders).

#### is\_read\_only

```
is_read_only: AutomationProperty
```

Return whether the value is read-only.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the read-only flag. |

#### large\_change

```
large_change: AutomationProperty
```

Return the value added or subtracted on a large change.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the large-change amount. |

#### maximum

```
maximum: AutomationProperty
```

Return the maximum value of the range.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the maximum value. |

#### minimum

```
minimum: AutomationProperty
```

Return the minimum value of the range.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the minimum value. |

#### small\_change

```
small_change: AutomationProperty
```

Return the value added or subtracted on a small change.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the small-change amount. |

#### value

```
value: AutomationProperty
```

Return the current value.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the current value. |

#### set\_value

```
set_value(value: float) -> None
```

Set the control's value.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `float` | The numeric value to set. | *required* |

### ScrollItemPattern

Bases: `PatternBase`

Represents the UI Automation ScrollItem pattern for items that can scroll into view.

#### scroll\_into\_view

```
scroll_into_view() -> None
```

Scroll the item into the visible region of its container.

### ScrollPattern

Bases: `PatternBase`

Represents the UI Automation Scroll pattern for controls that scroll their content.

#### horizontal\_scroll\_percent

```
horizontal_scroll_percent: AutomationProperty
```

Return the horizontal scroll position as a percentage.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the horizontal scroll percent. |

#### horizontal\_view\_size

```
horizontal_view_size: AutomationProperty
```

Return the horizontal viewport size as a percentage of the total content.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the horizontal view size. |

#### horizontally\_scrollable

```
horizontally_scrollable: AutomationProperty
```

Return whether the control can scroll horizontally.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the horizontal-scrollable flag. |

#### vertical\_scroll\_percent

```
vertical_scroll_percent: AutomationProperty
```

Return the vertical scroll position as a percentage.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the vertical scroll percent. |

#### vertical\_view\_size

```
vertical_view_size: AutomationProperty
```

Return the vertical viewport size as a percentage of the total content.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the vertical view size. |

#### vertically\_scrollable

```
vertically_scrollable: AutomationProperty
```

Return whether the control can scroll vertically.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the vertical-scrollable flag. |

#### scroll

```
scroll(
    horizontal_amount: ScrollAmount,
    vertical_amount: ScrollAmount,
) -> None
```

Scroll the content by the given horizontal and vertical amounts.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `horizontal_amount` | `ScrollAmount` | The horizontal scroll amount. | *required* |
| `vertical_amount` | `ScrollAmount` | The vertical scroll amount. | *required* |

#### set\_scroll\_percent

```
set_scroll_percent(
    horizontal_percent: float, vertical_percent: float
) -> None
```

Set the scroll position as horizontal and vertical percentages.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `horizontal_percent` | `float` | The horizontal scroll position (0-100), or `-1` for no change. | *required* |
| `vertical_percent` | `float` | The vertical scroll position (0-100), or `-1` for no change. | *required* |

### Selection2Pattern

Bases: `SelectionPattern`

Extends the Selection pattern with current/first/last selected item and item-count info.

#### current\_selected\_item

```
current_selected_item: AutomationProperty
```

Return the currently selected item.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the current selected element. |

#### first\_selected\_item

```
first_selected_item: AutomationProperty
```

Return the first selected item.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the first selected element. |

#### item\_count

```
item_count: AutomationProperty
```

Return the number of selected items.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the selected-item count. |

#### last\_selected\_item

```
last_selected_item: AutomationProperty
```

Return the last selected item.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the last selected element. |

### SelectionItemPattern

Bases: `PatternBase`

Represents the UI Automation SelectionItem pattern for individually selectable items.

#### is\_selected

```
is_selected: AutomationProperty
```

Return whether the item is selected.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the selected flag. |

#### selection\_container

```
selection_container: AutomationProperty
```

Return the container that holds the item.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the selection container element. |

#### add\_to\_selection

```
add_to_selection() -> None
```

Add the item to the current selection.

#### remove\_from\_selection

```
remove_from_selection() -> None
```

Remove the item from the current selection.

#### select

```
select() -> None
```

Select the item, deselecting any other selected items.

### SelectionPattern

Bases: `PatternBase`

Represents the UI Automation Selection pattern for containers of selectable items.

#### can\_select\_multiple

```
can_select_multiple: AutomationProperty
```

Return whether the container allows multiple items to be selected.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the multi-select flag. |

#### is\_selection\_required

```
is_selection_required: AutomationProperty
```

Return whether the container requires at least one item to be selected.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the selection-required flag. |

#### selection

```
selection: AutomationProperty
```

Return the currently selected items.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the selected elements. |

### SpreadsheetItemPattern

Bases: `PatternBase`

Represents the UI Automation SpreadsheetItem pattern for a single spreadsheet cell.

#### annotation\_objects

```
annotation_objects: AutomationProperty
```

Return the annotation elements associated with the cell.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the annotation elements. |

#### annotation\_types

```
annotation_types: AutomationProperty
```

Return the annotation type identifiers associated with the cell.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the annotation types. |

#### formula

```
formula: AutomationProperty
```

Return the formula of the cell.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the formula string. |

### SpreadsheetPattern

Bases: `PatternBase`

Represents the UI Automation Spreadsheet pattern for accessing cells by name.

#### get\_item\_by\_name

```
get_item_by_name(name: str) -> AutomationElement
```

Return the spreadsheet cell with the given name.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `name` | `str` | The name of the cell (e.g. `"A1"`). | *required* |

Returns:

| Type | Description |
| --- | --- |
| `AutomationElement` | The matching :class:`~flaui.core.automation_elements.AutomationElement`. |

### StylesPattern

Bases: `PatternBase`

Represents the UI Automation Styles pattern for elements with visual styling (e.g. cells).

#### extended\_properties

```
extended_properties: AutomationProperty
```

Return extended style properties as a string.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the extended properties. |

#### fill\_color

```
fill_color: AutomationProperty
```

Return the fill color of the element.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the fill color (ARGB int). |

#### fill\_pattern\_color

```
fill_pattern_color: AutomationProperty
```

Return the fill pattern color of the element.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the fill pattern color (ARGB int). |

#### fill\_pattern\_style

```
fill_pattern_style: AutomationProperty
```

Return the fill pattern style name.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the fill pattern style. |

#### shape

```
shape: AutomationProperty
```

Return the shape of the element.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the shape. |

#### style

```
style: AutomationProperty
```

Return the style identifier of the element.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` whose value is a :class:`~flaui.core.definitions.StyleType`. |

#### style\_name

```
style_name: AutomationProperty
```

Return the localized style name of the element.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the style name. |

### SynchronizedInputPattern

Bases: `PatternBase`

Represents the UI Automation SynchronizedInput pattern for coordinating input events.

#### cancel

```
cancel() -> None
```

Cancel listening for synchronized input.

#### start\_listening

```
start_listening(input_type: SynchronizedInputType) -> None
```

Begin listening for the given type of synchronized input.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `input_type` | `SynchronizedInputType` | The type of input event to listen for. | *required* |

### TableItemPattern

Bases: `PatternBase`

Represents the UI Automation TableItem pattern for a cell that knows its header items.

#### column\_header\_items

```
column_header_items: AutomationProperty
```

Return the column header items associated with the cell.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the column header items. |

#### row\_header\_items

```
row_header_items: AutomationProperty
```

Return the row header items associated with the cell.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the row header items. |

### TablePattern

Bases: `PatternBase`

Represents the UI Automation Table pattern for grids that expose header information.

#### column\_headers

```
column_headers: AutomationProperty
```

Return the column header elements of the table.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the column header elements. |

#### row\_headers

```
row_headers: AutomationProperty
```

Return the row header elements of the table.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the row header elements. |

#### row\_or\_column\_major

```
row_or_column_major: AutomationProperty
```

Return whether the table is row-major or column-major.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the `RowOrColumnMajor` value. |

### Text2Pattern

Bases: `TextPattern`

Extends the Text pattern with caret and annotation range lookups.

#### get\_caret\_range

```
get_caret_range() -> Tuple[TextRange, bool]
```

Return the text range of the caret and whether the caret is active.

Returns:

| Type | Description |
| --- | --- |
| `Tuple[TextRange, bool]` | A tuple `(caret_range, is_active)`. |

#### range\_from\_annotation

```
range_from_annotation(
    annotation: "AutomationElement",
) -> TextRange
```

Return the text range associated with an annotation element.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `annotation` | `'AutomationElement'` | The annotation element. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `TextRange` | A :class:`~flaui.core.text_range.TextRange` for the annotation. |

### TextChildPattern

Bases: `PatternBase`

Represents the UI Automation TextChild pattern for elements embedded inside text content.

#### text\_container

```
text_container: AutomationElement
```

Return the nearest ancestor that supports the Text pattern.

Returns:

| Type | Description |
| --- | --- |
| `AutomationElement` | The containing :class:`~flaui.core.automation_elements.AutomationElement`. |

#### text\_range

```
text_range: TextRange
```

Return the text range that encloses this child element.

Returns:

| Type | Description |
| --- | --- |
| `TextRange` | A :class:`~flaui.core.text_range.TextRange` for the element. |

### TextEditPattern

Bases: `TextPattern`

Extends the Text pattern with access to in-progress text composition (IME) ranges.

#### get\_active\_composition

```
get_active_composition() -> Optional[TextRange]
```

Return the text range of the active text composition, if any.

Returns:

| Type | Description |
| --- | --- |
| `Optional[TextRange]` | The active composition :class:`~flaui.core.text_range.TextRange`, or `None`. |

#### get\_conversion\_target

```
get_conversion_target() -> Optional[TextRange]
```

Return the text range of the current conversion target, if any.

Returns:

| Type | Description |
| --- | --- |
| `Optional[TextRange]` | The conversion target :class:`~flaui.core.text_range.TextRange`, or `None`. |

### TextPattern

Bases: `PatternBase`

Represents the UI Automation Text pattern for controls that expose rich text content.

#### document\_range

```
document_range: TextRange
```

Return a text range spanning the entire document.

Returns:

| Type | Description |
| --- | --- |
| `TextRange` | A :class:`~flaui.core.text_range.TextRange` over the whole document. |

#### supported\_text\_selection

```
supported_text_selection: SupportedTextSelection
```

Return the kind of text selection the control supports.

Returns:

| Type | Description |
| --- | --- |
| `SupportedTextSelection` | The supported text selection mode. |

#### get\_selection

```
get_selection() -> List[TextRange]
```

Return the currently selected text ranges.

Returns:

| Type | Description |
| --- | --- |
| `List[TextRange]` | A list of selected :class:`~flaui.core.text_range.TextRange` objects. |

#### get\_visible\_ranges

```
get_visible_ranges() -> List[TextRange]
```

Return the text ranges that are currently visible.

Returns:

| Type | Description |
| --- | --- |
| `List[TextRange]` | A list of visible :class:`~flaui.core.text_range.TextRange` objects. |

#### range\_from\_child

```
range_from_child(child: 'AutomationElement') -> TextRange
```

Return the text range that encloses a child element.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `child` | `'AutomationElement'` | The child element to locate. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `TextRange` | A :class:`~flaui.core.text_range.TextRange` enclosing the child. |

#### range\_from\_point

```
range_from_point(point: Point) -> TextRange
```

Return the degenerate text range nearest to a screen point.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `point` | `Point` | The screen point to locate. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `TextRange` | A :class:`~flaui.core.text_range.TextRange` at the point. |

### TogglePattern

Bases: `PatternBase`

Represents the UI Automation Toggle pattern for controls that cycle through states.

#### toggle\_state

```
toggle_state: AutomationProperty
```

Return the current toggle state.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the `ToggleState` value. |

#### toggle

```
toggle() -> None
```

Cycle the control to its next toggle state.

### Transform2Pattern

Bases: `TransformPattern`

Extends the Transform pattern with zoom capabilities.

#### can\_zoom

```
can_zoom: AutomationProperty
```

Return whether the control can be zoomed.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the can-zoom flag. |

#### zoom\_level

```
zoom_level: AutomationProperty
```

Return the current zoom level.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the zoom level. |

#### zoom\_maximum

```
zoom_maximum: AutomationProperty
```

Return the maximum zoom level.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the maximum zoom level. |

#### zoom\_minimum

```
zoom_minimum: AutomationProperty
```

Return the minimum zoom level.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the minimum zoom level. |

#### zoom

```
zoom(zoom: float) -> None
```

Zoom the control to the given level.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `zoom` | `float` | The target zoom level. | *required* |

#### zoom\_by\_unit

```
zoom_by_unit(zoom_unit: ZoomUnit) -> None
```

Zoom the control by a discrete unit.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `zoom_unit` | `ZoomUnit` | The zoom unit (increment/decrement amount). | *required* |

### TransformPattern

Bases: `PatternBase`

Represents the UI Automation Transform pattern for movable, resizable, rotatable controls.

#### can\_move

```
can_move: AutomationProperty
```

Return whether the control can be moved.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the can-move flag. |

#### can\_resize

```
can_resize: AutomationProperty
```

Return whether the control can be resized.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the can-resize flag. |

#### can\_rotate

```
can_rotate: AutomationProperty
```

Return whether the control can be rotated.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the can-rotate flag. |

#### move

```
move(x: float, y: float) -> None
```

Move the control to the given screen coordinates.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `x` | `float` | The target x-coordinate. | *required* |
| `y` | `float` | The target y-coordinate. | *required* |

#### resize

```
resize(width: float, height: float) -> None
```

Resize the control to the given dimensions.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `width` | `float` | The target width. | *required* |
| `height` | `float` | The target height. | *required* |

#### rotate

```
rotate(degrees: float) -> None
```

Rotate the control by the given number of degrees.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `degrees` | `float` | The rotation in degrees. | *required* |

### ValuePattern

Bases: `PatternBase`

Represents the UI Automation Value pattern for reading and setting a control's text value.

#### is\_read\_only

```
is_read_only: AutomationProperty
```

Return whether the value is read-only.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the read-only flag. |

#### value

```
value: AutomationProperty
```

Return the current value.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the value string. |

#### set\_value

```
set_value(value: str) -> None
```

Set the control's value.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `str` | The value to set. | *required* |

### VirtualizedItemPattern

Bases: `PatternBase`

Represents the UI Automation VirtualizedItem pattern for items that can be realized on demand.

#### realize

```
realize() -> None
```

Realize the virtualized item, making it a full member of the automation tree.

### WindowPattern

Bases: `PatternBase`

Represents the UI Automation Window pattern for top-level and child windows.

#### can\_maximize

```
can_maximize: AutomationProperty
```

Return whether the window can be maximized.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the can-maximize flag. |

#### can\_minimize

```
can_minimize: AutomationProperty
```

Return whether the window can be minimized.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the can-minimize flag. |

#### is\_modal

```
is_modal: AutomationProperty
```

Return whether the window is modal.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the modal flag. |

#### is\_topmost

```
is_topmost: AutomationProperty
```

Return whether the window is top-most.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the top-most flag. |

#### window\_interaction\_state

```
window_interaction_state: AutomationProperty
```

Return the window's current interaction state.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the `WindowInteractionState` value. |

#### window\_visual\_state

```
window_visual_state: AutomationProperty
```

Return the window's current visual state.

Returns:

| Type | Description |
| --- | --- |
| `AutomationProperty` | An :class:`AutomationProperty` wrapping the `WindowVisualState` value. |

#### close

```
close() -> None
```

Close the window.

#### set\_window\_visual\_state

```
set_window_visual_state(state: WindowVisualState) -> None
```

Set the window's visual state.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `state` | `WindowVisualState` | The desired visual state (normal, maximized, or minimized). | *required* |

#### wait\_for\_input\_idle

```
wait_for_input_idle(milliseconds: int) -> bool
```

Wait until the window is ready to accept input, or the timeout elapses.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `milliseconds` | `int` | The maximum time to wait, in milliseconds. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `bool` | `True` if the window became idle within the timeout, else `False`. |

## Text ranges

The Text patterns (`TextPattern`, `Text2Pattern`, `TextEditPattern`, `TextChildPattern`) return `TextRange` objects, the Python wrapper around C\# `ITextRange`.

## flaui.core.text\_range

Python wrapper for the C\# `FlaUI.Core.ITextRange` type.

A text range represents a contiguous span of text within a control that supports the Text pattern. The wrapper mirrors `ITextRange` one-to-one; the native object stays reachable via :attr:`TextRange.raw_text_range`.

### TextRange

Bases: `BaseModel`

Represents a span of text within a Text-pattern control (mirrors C\# `ITextRange`).

#### add\_to\_selection

```
add_to_selection() -> None
```

Add the text range to the current selection.

#### clone

```
clone() -> 'TextRange'
```

Return a copy of the text range.

Returns:

| Type | Description |
| --- | --- |
| `'TextRange'` | A new :class:`TextRange` with the same span. |

#### compare

```
compare(other: 'TextRange') -> bool
```

Return whether this range spans the same text as another.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `other` | `'TextRange'` | The range to compare against. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `bool` | `True` if both ranges have identical endpoints. |

#### compare\_endpoints

```
compare_endpoints(
    src_endpoint: TextPatternRangeEndpoint,
    target_range: "TextRange",
    target_endpoint: TextPatternRangeEndpoint,
) -> int
```

Compare an endpoint of this range with an endpoint of another range.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `src_endpoint` | `TextPatternRangeEndpoint` | The endpoint of this range to compare. | *required* |
| `target_range` | `'TextRange'` | The other range. | *required* |
| `target_endpoint` | `TextPatternRangeEndpoint` | The endpoint of the other range to compare. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `int` | Negative, zero, or positive if this endpoint is before, at, or after the target. |

#### expand\_to\_enclosing\_unit

```
expand_to_enclosing_unit(text_unit: TextUnit) -> None
```

Expand the range to the nearest enclosing unit boundary.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `text_unit` | `TextUnit` | The text unit to expand to. | *required* |

#### find\_attribute

```
find_attribute(
    attribute: Any, value: Any, backward: bool
) -> Optional["TextRange"]
```

Find a sub-range with the given text attribute value.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `attribute` | `Any` | The C\# `TextAttributeId` to search for. | *required* |
| `value` | `Any` | The attribute value to match. | *required* |
| `backward` | `bool` | Search backward from the end when `True`. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Optional['TextRange']` | The matching :class:`TextRange`, or `None` if not found. |

#### find\_text

```
find_text(
    text: str, backward: bool, ignore_case: bool
) -> Optional["TextRange"]
```

Find a sub-range containing the given text.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `text` | `str` | The text to find. | *required* |
| `backward` | `bool` | Search backward from the end when `True`. | *required* |
| `ignore_case` | `bool` | Match case-insensitively when `True`. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Optional['TextRange']` | The matching :class:`TextRange`, or `None` if not found. |

#### get\_attribute\_value

```
get_attribute_value(
    attribute: Union[TextAttributeId, Any],
) -> Any
```

Return the value of a text attribute over the range.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `attribute` | `Union[TextAttributeId, Any]` | The :class:`~flaui.core.identifiers.TextAttributeId` (or raw C\# id) to read. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Any` | The attribute value converted like :attr:`AutomationProperty.value` (Python enums, `Point`, `Rectangle`, ...); the native "mixed" sentinel is returned as-is when the attribute varies over the range. |

#### get\_bounding\_rectangles

```
get_bounding_rectangles() -> List[Rectangle]
```

Return the bounding rectangles of the text in the range.

Returns:

| Type | Description |
| --- | --- |
| `List[Rectangle]` | A list of :class:`Rectangle` for each line in the range. |

#### get\_children

```
get_children() -> List[AutomationElement]
```

Return the embedded child elements within the range.

Returns:

| Type | Description |
| --- | --- |
| `List[AutomationElement]` | A list of child automation elements. |

#### get\_enclosing\_element

```
get_enclosing_element() -> AutomationElement
```

Return the innermost element that encloses the range.

Returns:

| Type | Description |
| --- | --- |
| `AutomationElement` | The enclosing :class:`~flaui.core.automation_elements.AutomationElement`. |

#### get\_text

```
get_text(max_length: int = -1) -> str
```

Return the plain text of the range.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `max_length` | `int` | Maximum number of characters to return, or `-1` for all. | `-1` |

Returns:

| Type | Description |
| --- | --- |
| `str` | The text of the range. |

#### move

```
move(unit: TextUnit, count: int) -> int
```

Move the range by the given number of text units.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `unit` | `TextUnit` | The unit to move by. | *required* |
| `count` | `int` | The number of units to move (negative moves backward). | *required* |

Returns:

| Type | Description |
| --- | --- |
| `int` | The number of units actually moved. |

#### move\_endpoint\_by\_range

```
move_endpoint_by_range(
    src_endpoint: TextPatternRangeEndpoint,
    target_range: "TextRange",
    target_endpoint: TextPatternRangeEndpoint,
) -> None
```

Move an endpoint of this range to an endpoint of another range.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `src_endpoint` | `TextPatternRangeEndpoint` | The endpoint of this range to move. | *required* |
| `target_range` | `'TextRange'` | The range whose endpoint becomes the new position. | *required* |
| `target_endpoint` | `TextPatternRangeEndpoint` | The endpoint of the target range to move to. | *required* |

#### move\_endpoint\_by\_unit

```
move_endpoint_by_unit(
    endpoint: TextPatternRangeEndpoint,
    unit: TextUnit,
    count: int,
) -> int
```

Move an endpoint of the range by the given number of text units.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `endpoint` | `TextPatternRangeEndpoint` | The endpoint to move. | *required* |
| `unit` | `TextUnit` | The unit to move by. | *required* |
| `count` | `int` | The number of units to move (negative moves backward). | *required* |

Returns:

| Type | Description |
| --- | --- |
| `int` | The number of units actually moved. |

#### remove\_from\_selection

```
remove_from_selection() -> None
```

Remove the text range from the current selection.

#### scroll\_into\_view

```
scroll_into_view(align_to_top: bool) -> None
```

Scroll the range into view.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `align_to_top` | `bool` | Align the range to the top of the viewport when `True`. | *required* |

#### select

```
select() -> None
```

Select the text range, replacing any existing selection.

#### validate\_text\_range\_exists

```
validate_text_range_exists(
    v: Any, info: ValidationInfo
) -> Any
```

Validate the native text range exists.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `v` | `Any` | Raw C\# ITextRange object. | *required* |
| `info` | `ValidationInfo` | Pydantic validation info. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Any` | The validated raw text range. |

Raises:

| Type | Description |
| --- | --- |
| `ElementNotFound` | If the text range is `None`. |
