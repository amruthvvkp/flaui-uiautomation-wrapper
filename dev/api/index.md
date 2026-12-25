# API Reference

Auto-generated with mkdocstrings from the FlaUI Python wrapper. Element-specific method counts below refer to methods defined on the element (not inherited base methods); each page shows all available methods and properties.

## Core

- [Automation](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/automation/index.md>) — entrypoint (UIA2/UIA3 selection, condition factory access)
- [Application](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/application/index.md>) — launch/attach, main window
- [Automation Element](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/automation_element/index.md>) — base element operations and `as_*` conversions
- [Condition Factory](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/condition_factory/index.md>) — build search conditions
- [Definitions](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/definitions/index.md>) — `FlaUI.Core.Definitions` enums, converted at the boundary

## Input

- [Mouse](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/mouse/index.md>) — 15 mouse operations with `post_wait`
- [Keyboard](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/keyboard/index.md>) — typing, modifiers, context manager
- [Wait](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/wait/index.md>) — wait helpers

## Tools

- [Retry](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/retry/index.md>) — polling helpers
- [Cache Request](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/cache_request/index.md>) — caching scope
- [Drawing](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/drawing/index.md>) — Point/Rectangle/Color wrappers
- [Collections](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/collections/index.md>) — type conversion utilities
- [Exceptions](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/exceptions/index.md>) — translated exception types

## Elements (by category, element-specific methods)

**Interactive**

- [Button](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/button/index.md>) — 4 methods (click, double\_click, right\_click, invoke)
- [CheckBox](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/checkbox/index.md>) — 2 methods (toggle, toggle\_state)
- [RadioButton](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/radiobutton/index.md>) — 2 methods (select, is\_selected)
- [ToggleButton](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/togglebutton/index.md>) — 2 methods (toggle, toggle\_state)
- [ComboBox](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/combobox/index.md>) — 4 methods (select, expand, collapse, items)
- [ComboBoxItem](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/combobox_item/index.md>) — 2 methods (select, is\_selected)
- [TextBox](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/textbox/index.md>) — 5 methods (enter, append\_text, clear, select\_all, text)
- [Slider](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/slider/index.md>) — 3 methods (set\_value, value, range)
- [Spinner](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/spinner/index.md>) — 3 methods (increment, decrement, value)
- [TabItem](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/tab_item/index.md>) — 2 methods (select, is\_selected)

**Containers**

- [Window](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/window/index.md>) — 6 methods (close, patterns, dialogs, visibility, resize)
- [Menu](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/menu/index.md>) — 3 methods (items, select, invoke)
- [Tab](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/tab/index.md>) — 2 methods (select\_tab\_item, selected\_tab)
- [ListBox](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/listbox/index.md>) — 3 methods (items, select, selected\_item)
- [Tree](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/tree/index.md>) — 4 methods (nodes, expand\_all, collapse\_all, select\_path)
- [Grid](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/grid/index.md>) — 4 methods (rows, columns, cells, get\_item)
- [DataGridView](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/datagridview/index.md>) — 5 methods (rows, cells, headers, select\_cell, scroll\_into\_view)
- [Calendar](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/calendar/index.md>) — 3 methods (selected\_date, set\_date, patterns)

**Display**

- [Label](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/label/index.md>) — 1 method (text)
- [ProgressBar](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/progressbar/index.md>) — 2 methods (value, is\_indeterminate)

**Complex**

- [DateTimePicker](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/datetimepicker/index.md>) — 4 methods (value, set\_value, parts, open)
- [MenuItem](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/menu_item/index.md>) — 3 methods (invoke, expand, collapse)
- [TreeItem](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/tree_item/index.md>) — 4 methods (expand, collapse, children, select)
- [ListBoxItem](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/listbox_item/index.md>) — 2 methods (select, is\_selected)
- [Thumb](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/thumb/index.md>) — 2 methods (drag, position)
- [TitleBar](<https://amruthvvkp.github.io/flaui-uiautomation-wrapper/dev/api/elements/titlebar/index.md>) — 2 methods (close, buttons)

> [!WARNING]
>
> **UIA2/UIA3 modules are in active porting**
>
> UIA2 and UIA3 interop are still being ported from C\#. Minor API changes are possible before final release.
