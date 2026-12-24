"""
Python wrapper for the C# FlaUI.Core.CacheRequest class.
Mirrors the C# API and exposes a high-level interface for cache requests.
"""

from __future__ import annotations

from contextlib import contextmanager
import logging
from typing import Any, Generator, List, Optional, Union

# Import the C# CacheRequest class via PythonNet
from FlaUI.Core import CacheRequest as CSCacheRequest  # pyright: ignore

from flaui.core.condition_factory import PropertyCondition, wrap_condition
from flaui.core.definitions import AutomationElementMode, TreeScope, to_cs_enum, to_python_enum
from flaui.core.identifiers import IdentifierBase, PatternId, PropertyId
from flaui.lib.exceptions import handle_csharp_exceptions, translate_exceptions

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
    @handle_csharp_exceptions
    def automation_element_mode(self) -> AutomationElementMode:
        """Get or set the automation element mode.

        :return: The current :class:`~flaui.core.definitions.AutomationElementMode`.
        """
        return to_python_enum(self.raw_cache_request.AutomationElementMode, AutomationElementMode)

    @automation_element_mode.setter
    @handle_csharp_exceptions
    def automation_element_mode(self, value: Union[AutomationElementMode, Any]) -> None:
        """Set the automation element mode.

        :param value: An :class:`~flaui.core.definitions.AutomationElementMode` (or a raw C# value).
        """
        self.raw_cache_request.AutomationElementMode = to_cs_enum(value)

    @property
    @handle_csharp_exceptions
    def tree_filter(self) -> PropertyCondition:
        """Get or set the tree filter.

        :return: The filter as a Python condition (:class:`~flaui.core.condition_factory.TrueCondition`,
            :class:`~flaui.core.condition_factory.AndCondition`, ... as appropriate).
        """
        return wrap_condition(self.raw_cache_request.TreeFilter)

    @tree_filter.setter
    @handle_csharp_exceptions
    def tree_filter(self, value: Union[PropertyCondition, Any]) -> None:
        """Set the tree filter.

        :param value: A Python condition, or a raw C# ``ConditionBase``.
        """
        self.raw_cache_request.TreeFilter = getattr(value, "cs_condition", value)

    @property
    @handle_csharp_exceptions
    def tree_scope(self) -> TreeScope:
        """Get or set the tree scope.

        :return: The current :class:`~flaui.core.definitions.TreeScope`.
        """
        return to_python_enum(self.raw_cache_request.TreeScope, TreeScope)

    @tree_scope.setter
    @handle_csharp_exceptions
    def tree_scope(self, value: Union[TreeScope, Any]) -> None:
        """Set the tree scope.

        :param value: A :class:`~flaui.core.definitions.TreeScope` (or a raw C# value).
        """
        self.raw_cache_request.TreeScope = to_cs_enum(value)

    @property
    @handle_csharp_exceptions
    def patterns(self) -> List[PatternId]:
        """Get the patterns that will be cached.

        :return: The registered patterns as :class:`~flaui.core.identifiers.PatternId` wrappers.
        """
        return [PatternId(raw=_) for _ in self.raw_cache_request.Patterns]

    @property
    @handle_csharp_exceptions
    def properties(self) -> List[PropertyId]:
        """Get the properties that will be cached.

        :return: The registered properties as :class:`~flaui.core.identifiers.PropertyId` wrappers.
        """
        return [PropertyId(raw=_) for _ in self.raw_cache_request.Properties]

    @handle_csharp_exceptions
    def add(self, identifier: Union[PatternId, PropertyId, Any]) -> None:
        """Add a pattern or property to the cache request (C# ``CacheRequest.Add``).

        C# overloads ``Add`` for ``PatternId`` and ``PropertyId``; this method accepts either, as the
        Python :class:`~flaui.core.identifiers.PatternId` / :class:`~flaui.core.identifiers.PropertyId`
        wrappers or as the raw C# identifiers (e.g. ``automation.cs_automation.PropertyLibrary.Element.Name``).

        :param identifier: The pattern or property identifier to cache.
        """
        self.raw_cache_request.Add(identifier.raw if isinstance(identifier, IdentifierBase) else identifier)

    @handle_csharp_exceptions
    def add_pattern(self, pattern: Union[PatternId, Any]) -> None:
        """Add a pattern to the cache request.

        :param pattern: The pattern identifier, wrapped or raw C#.
        """
        self.add(pattern)

    @handle_csharp_exceptions
    def add_property(self, property_: Union[PropertyId, Any]) -> None:
        """Add a property to the cache request.

        :param property_: The property identifier, wrapped or raw C#.
        """
        self.add(property_)

    @contextmanager
    def activate(self) -> Any:
        """Activate the cache request. Returns a context manager/disposable."""
        with translate_exceptions("activate"):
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
    @handle_csharp_exceptions
    def is_caching_active(cls) -> bool:
        """Check if caching is currently active."""
        return CSCacheRequest.IsCachingActive

    @classmethod
    @handle_csharp_exceptions
    def current(cls) -> Optional[CacheRequest]:
        """Get the current active CacheRequest, if any."""
        cs_current = CSCacheRequest.Current
        if cs_current is not None:
            return CacheRequest(raw_cache_request=cs_current)
        return None

    @classmethod
    @handle_csharp_exceptions
    def push(cls, cache_request: "CacheRequest") -> None:
        """Push a CacheRequest onto the stack."""
        CSCacheRequest.Push(cache_request.raw_cache_request)

    @classmethod
    @handle_csharp_exceptions
    def pop(cls) -> None:
        """Pop the top CacheRequest from the stack."""
        CSCacheRequest.Pop()

    @classmethod
    @contextmanager
    def force_no_cache(cls) -> Generator[None, None, None]:
        """Force no cache for the duration of a ``with`` block (C# ``CacheRequest.ForceNoCache``)."""
        with translate_exceptions("force_no_cache"):
            disposable = CSCacheRequest.ForceNoCache()
        try:
            yield
        finally:
            disposable.Dispose()
