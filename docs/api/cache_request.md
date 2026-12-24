# Cache Request

!!! warning "Set the mode to `Full` if you use the elements afterwards"
    As in C#, a new `CacheRequest` returns elements that hold only the cached data. Using one after
    the request ends, or reading a property you did not add, raises `SystemException`. UIA2 says the
    element "contains only cached data", but UIA3 only reports `E_FAIL`. To keep a live reference:

    ```python
    from flaui.core.definitions import AutomationElementMode

    cache_request.automation_element_mode = AutomationElementMode.Full
    ```

::: flaui.core.cache_request.CacheRequest
