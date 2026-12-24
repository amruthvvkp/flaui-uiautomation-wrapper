"""
Python wrapper for the C# FlaUI.Core.CacheRequest class.
Mirrors the C# API and exposes a high-level interface for cache requests.
"""

from __future__ import annotations

from contextlib import contextmanager
import logging
from typing import Any, Optional, Union

# Import the C# CacheRequest class via PythonNet
from FlaUI.Core import CacheRequest as CSCacheRequest  # pyright: ignore

from flaui.core.definitions import TreeScope
from flaui.core.identifiers import IdentifierBase, PatternId, PropertyId
from flaui.lib.exceptions import handle_csharp_exceptions

logger = logging.getLogger(__name__)


class CacheRequest:
    """
    Python wrapper for FlaUI.Core.CacheRequest.

    As in C#, a new request has :attr:`automation_element_mode` set to ``AutomationElementMode.None_``.
    Elements found with it hold only the cached data: reading anything else, or using the element
    after the request ends, raises. Set the mode to ``AutomationElementMode.Full`` to keep them usable.
    """

    def __init__(self, raw_cache_request: Optional[Any] = None) -> None:
        """Initialize CacheRequest.

        :param raw_cache_request: A C# ``CacheRequest`` to wrap; ``None`` constructs a new one.
        """
        self.raw_cache_request = CSCacheRequest() if raw_cache_request is None else raw_cache_request

    @property
    def automation_element_mode(self) -> Any:
        """Get or set the automation element mode."""
        return self.raw_cache_request.AutomationElementMode

    @automation_element_mode.setter
    def automation_element_mode(self, value: Any) -> None:
        """Get or set the automation element mode."""
        # Python.NET 3.0 requires extracting the underlying C# enum value
        from flaui.core.definitions import AutomationElementMode

        if isinstance(value, AutomationElementMode):
            self.raw_cache_request.AutomationElementMode = value.value
        else:
            self.raw_cache_request.AutomationElementMode = value

    @property
    def tree_filter(self) -> Any:
        """Get or set the tree filter."""
        return self.raw_cache_request.TreeFilter

    @tree_filter.setter
    def tree_filter(self, value: Any) -> None:
        """Get or set the tree filter."""
        self.raw_cache_request.TreeFilter = value

    @property
    def tree_scope(self) -> TreeScope:
        """Get or set the tree scope."""
        return self.raw_cache_request.TreeScope

    @tree_scope.setter
    def tree_scope(self, value: TreeScope) -> None:
        """Get or set the tree scope."""
        self.raw_cache_request.TreeScope = value.value

    @property
    def patterns(self) -> Any:
        """Get or set the patterns."""
        return self.raw_cache_request.Patterns

    @property
    def properties(self) -> Any:
        """Get or set the properties."""
        return self.raw_cache_request.Properties

    @handle_csharp_exceptions
    def add(self, identifier: Union[PatternId, PropertyId, Any]) -> None:
        """Add a pattern or property to the cache request (C# ``CacheRequest.Add``).

        C# overloads ``Add`` for ``PatternId`` and ``PropertyId``; this method accepts either, as the
        Python :class:`~flaui.core.identifiers.PatternId` / :class:`~flaui.core.identifiers.PropertyId`
        wrappers or as the raw C# identifiers (e.g. ``automation.cs_automation.PropertyLibrary.Element.Name``).

        :param identifier: The pattern or property identifier to cache.
        """
        self.raw_cache_request.Add(identifier.raw if isinstance(identifier, IdentifierBase) else identifier)

    def add_pattern(self, pattern: Union[PatternId, Any]) -> None:
        """Add a pattern to the cache request.

        :param pattern: The pattern identifier, wrapped or raw C#.
        """
        self.add(pattern)

    def add_property(self, property_: Union[PropertyId, Any]) -> None:
        """Add a property to the cache request.

        :param property_: The property identifier, wrapped or raw C#.
        """
        self.add(property_)

    @contextmanager
    def activate(self) -> Any:
        """Activate the cache request. Returns a context manager/disposable."""
        disposable = self.raw_cache_request.Activate()
        try:
            yield
        finally:
            # C# IDisposable typically exposes Dispose()
            try:
                disposable.Dispose()
            except Exception:
                # Fallback if pythonnet provides lowercase method
                try:
                    disposable.dispose()
                except Exception:
                    logger.debug("Failed to dispose the cache-request activation", exc_info=True)

    @classmethod
    def is_caching_active(cls) -> bool:
        """Check if caching is currently active."""
        return CSCacheRequest.IsCachingActive

    @classmethod
    def current(cls) -> Optional[CacheRequest]:
        """Get the current active CacheRequest, if any."""
        cs_current = CSCacheRequest.Current
        if cs_current is not None:
            return CacheRequest(raw_cache_request=cs_current)
        return None

    @classmethod
    def push(cls, cache_request: "CacheRequest") -> None:
        """Push a CacheRequest onto the stack."""
        CSCacheRequest.Push(cache_request.raw_cache_request)

    @classmethod
    def pop(cls) -> None:
        """Pop the top CacheRequest from the stack."""
        CSCacheRequest.Pop()

    @classmethod
    def force_no_cache(cls) -> Any:
        """Force no cache."""
        return CSCacheRequest.ForceNoCache()
