# Slider

!!! warning "WinForms with UIA3 uses percentages"
    In a UIA3-only process, a WinForms slider has no range, only a value from 0 to 100. On a slider
    that runs from 0 to 10, `slider.value = 7` means 7% and reads back as `0`; use `70` instead.
    `is_only_value` is `True` when this applies, so check it before setting a value:

    ```python
    slider.value = 70 if slider.is_only_value else 7
    ```

    If the same process used UIA2 first, UIA3 can report the real range instead, so don't
    assume either scale.

::: flaui.core.automation_elements.Slider
