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
from flaui.modules.automation import Automation

logger = logging.getLogger(__name__)


class CacheRequest:
    """
    Python wrapper for FlaUI.Core.CacheRequest.
    """

    def __init__(self, _cs_instance: Optional[Any] = None) -> None:
        """Initialize CacheRequest.

        Accepts either:
        - None: constructs a new C# CacheRequest()
        - A C# CacheRequest instance
        - An Automation wrapper: constructs C# CacheRequest(automation.cs_automation)
        """
        if _cs_instance is None:
            self._cs_instance = CSCacheRequest()
        elif isinstance(_cs_instance, Automation):
            # Some FlaUI versions expose only the parameterless constructor.
            # When an Automation wrapper is provided, fall back to a default CacheRequest.
            self._cs_instance = CSCacheRequest()
        else:
            # Assume it's already a C# CacheRequest instance
            self._cs_instance = _cs_instance

    @property
    @handle_csharp_exceptions
    def automation_element_mode(self) -> AutomationElementMode:
        """Get or set the automation element mode.

        :return: The current :class:`~flaui.core.definitions.AutomationElementMode`.
        """
        return to_python_enum(self._cs_instance.AutomationElementMode, AutomationElementMode)

    @automation_element_mode.setter
    @handle_csharp_exceptions
    def automation_element_mode(self, value: Union[AutomationElementMode, Any]) -> None:
        """Set the automation element mode.

        :param value: An :class:`~flaui.core.definitions.AutomationElementMode` (or a raw C# value).
        """
        self._cs_instance.AutomationElementMode = to_cs_enum(value)

    @property
    @handle_csharp_exceptions
    def tree_filter(self) -> PropertyCondition:
        """Get or set the tree filter.

        :return: The filter as a Python condition (:class:`~flaui.core.condition_factory.TrueCondition`,
            :class:`~flaui.core.condition_factory.AndCondition`, ... as appropriate).
        """
        return wrap_condition(self._cs_instance.TreeFilter)

    @tree_filter.setter
    @handle_csharp_exceptions
    def tree_filter(self, value: Union[PropertyCondition, Any]) -> None:
        """Set the tree filter.

        :param value: A Python condition, or a raw C# ``ConditionBase``.
        """
        self._cs_instance.TreeFilter = getattr(value, "cs_condition", value)

    @property
    @handle_csharp_exceptions
    def tree_scope(self) -> TreeScope:
        """Get or set the tree scope.

        :return: The current :class:`~flaui.core.definitions.TreeScope`.
        """
        return to_python_enum(self._cs_instance.TreeScope, TreeScope)

    @tree_scope.setter
    @handle_csharp_exceptions
    def tree_scope(self, value: Union[TreeScope, Any]) -> None:
        """Set the tree scope.

        :param value: A :class:`~flaui.core.definitions.TreeScope` (or a raw C# value).
        """
        self._cs_instance.TreeScope = to_cs_enum(value)

    @property
    @handle_csharp_exceptions
    def patterns(self) -> List[PatternId]:
        """Get the patterns that will be cached.

        :return: The registered patterns as :class:`~flaui.core.identifiers.PatternId` wrappers.
        """
        return [PatternId(raw=_) for _ in self._cs_instance.Patterns]

    @property
    @handle_csharp_exceptions
    def properties(self) -> List[PropertyId]:
        """Get the properties that will be cached.

        :return: The registered properties as :class:`~flaui.core.identifiers.PropertyId` wrappers.
        """
        return [PropertyId(raw=_) for _ in self._cs_instance.Properties]

    @handle_csharp_exceptions
    def add(self, identifier: Union[PatternId, PropertyId, Any]) -> None:
        """Add a pattern or property to the cache request (C# ``CacheRequest.Add``).

        C# overloads ``Add`` for ``PatternId`` and ``PropertyId``; this method accepts either, as the
        Python :class:`~flaui.core.identifiers.PatternId` / :class:`~flaui.core.identifiers.PropertyId`
        wrappers or as the raw C# identifiers (e.g. ``automation.cs_automation.PropertyLibrary.Element.Name``).

        :param identifier: The pattern or property identifier to cache.
        """
        self._cs_instance.Add(identifier.raw if isinstance(identifier, IdentifierBase) else identifier)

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
            disposable = self._cs_instance.Activate()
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
            return CacheRequest(_cs_instance=cs_current)
        return None

    @classmethod
    @handle_csharp_exceptions
    def push(cls, cache_request: "CacheRequest") -> None:
        """Push a CacheRequest onto the stack."""
        CSCacheRequest.Push(cache_request._cs_instance)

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
