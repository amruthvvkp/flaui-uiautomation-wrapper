# API Reference

Auto-generated with mkdocstrings from the FlaUI Python wrapper. Element-specific method counts below refer to methods defined on the element (not inherited base methods); each page shows all available methods and properties.

## Core

- [Automation](<https://pyflaui.dev/dev/api/automation/index.md>) — entrypoint (UIA2/UIA3 selection, condition factory access)
- [Application](<https://pyflaui.dev/dev/api/application/index.md>) — launch/attach, main window
- [Automation Element](<https://pyflaui.dev/dev/api/automation_element/index.md>) — base element operations and `as_*` conversions
- [Condition Factory](<https://pyflaui.dev/dev/api/condition_factory/index.md>) — build search conditions
- [Definitions](<https://pyflaui.dev/dev/api/definitions/index.md>) — `FlaUI.Core.Definitions` enums, converted at the boundary

## Input

- [Mouse](<https://pyflaui.dev/dev/api/mouse/index.md>) — 15 mouse operations with `post_wait`
- [Keyboard](<https://pyflaui.dev/dev/api/keyboard/index.md>) — typing, modifiers, context manager
- [Wait](<https://pyflaui.dev/dev/api/wait/index.md>) — wait helpers

## Tools

- [Retry](<https://pyflaui.dev/dev/api/retry/index.md>) — polling helpers
- [Cache Request](<https://pyflaui.dev/dev/api/cache_request/index.md>) — caching scope
- [Drawing](<https://pyflaui.dev/dev/api/drawing/index.md>) — Point/Rectangle/Color wrappers
- [Collections](<https://pyflaui.dev/dev/api/collections/index.md>) — type conversion utilities
- [Exceptions](<https://pyflaui.dev/dev/api/exceptions/index.md>) — translated exception types

## Elements (by category, element-specific methods)

**Interactive**

- [Button](<https://pyflaui.dev/dev/api/elements/button/index.md>) — 4 methods (click, double\_click, right\_click, invoke)
- [CheckBox](<https://pyflaui.dev/dev/api/elements/checkbox/index.md>) — 2 methods (toggle, toggle\_state)
- [RadioButton](<https://pyflaui.dev/dev/api/elements/radiobutton/index.md>) — 2 methods (select, is\_selected)
- [ToggleButton](<https://pyflaui.dev/dev/api/elements/togglebutton/index.md>) — 2 methods (toggle, toggle\_state)
- [ComboBox](<https://pyflaui.dev/dev/api/elements/combobox/index.md>) — 4 methods (select, expand, collapse, items)
- [ComboBoxItem](<https://pyflaui.dev/dev/api/elements/combobox_item/index.md>) — 2 methods (select, is\_selected)
- [TextBox](<https://pyflaui.dev/dev/api/elements/textbox/index.md>) — 5 methods (enter, append\_text, clear, select\_all, text)
- [Slider](<https://pyflaui.dev/dev/api/elements/slider/index.md>) — 3 methods (set\_value, value, range)
- [Spinner](<https://pyflaui.dev/dev/api/elements/spinner/index.md>) — 3 methods (increment, decrement, value)
- [TabItem](<https://pyflaui.dev/dev/api/elements/tab_item/index.md>) — 2 methods (select, is\_selected)

**Containers**

- [Window](<https://pyflaui.dev/dev/api/elements/window/index.md>) — 6 methods (close, patterns, dialogs, visibility, resize)
- [Menu](<https://pyflaui.dev/dev/api/elements/menu/index.md>) — 3 methods (items, select, invoke)
- [Tab](<https://pyflaui.dev/dev/api/elements/tab/index.md>) — 2 methods (select\_tab\_item, selected\_tab)
- [ListBox](<https://pyflaui.dev/dev/api/elements/listbox/index.md>) — 3 methods (items, select, selected\_item)
- [Tree](<https://pyflaui.dev/dev/api/elements/tree/index.md>) — 4 methods (nodes, expand\_all, collapse\_all, select\_path)
- [Grid](<https://pyflaui.dev/dev/api/elements/grid/index.md>) — 4 methods (rows, columns, cells, get\_item)
- [DataGridView](<https://pyflaui.dev/dev/api/elements/datagridview/index.md>) — 5 methods (rows, cells, headers, select\_cell, scroll\_into\_view)
- [Calendar](<https://pyflaui.dev/dev/api/elements/calendar/index.md>) — 3 methods (selected\_date, set\_date, patterns)

**Display**

- [Label](<https://pyflaui.dev/dev/api/elements/label/index.md>) — 1 method (text)
- [ProgressBar](<https://pyflaui.dev/dev/api/elements/progressbar/index.md>) — 2 methods (value, is\_indeterminate)

**Complex**

- [DateTimePicker](<https://pyflaui.dev/dev/api/elements/datetimepicker/index.md>) — 4 methods (value, set\_value, parts, open)
- [MenuItem](<https://pyflaui.dev/dev/api/elements/menu_item/index.md>) — 3 methods (invoke, expand, collapse)
- [TreeItem](<https://pyflaui.dev/dev/api/elements/tree_item/index.md>) — 4 methods (expand, collapse, children, select)
- [ListBoxItem](<https://pyflaui.dev/dev/api/elements/listbox_item/index.md>) — 2 methods (select, is\_selected)
- [Thumb](<https://pyflaui.dev/dev/api/elements/thumb/index.md>) — 2 methods (drag, position)
- [TitleBar](<https://pyflaui.dev/dev/api/elements/titlebar/index.md>) — 2 methods (close, buttons)

> [!WARNING]
>
> **UIA2/UIA3 modules are in active porting**
>
> UIA2 and UIA3 interop are still being ported from C\#. Minor API changes are possible before final release.
