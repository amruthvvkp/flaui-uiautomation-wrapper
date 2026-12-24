"""This module contains collections which can effective handle data transition between C# and Python."""

from datetime import date, timedelta
from typing import Any, Dict, List

import arrow
from System import DateTime as CSDateTime, TimeSpan  # pyright: ignore[reportMissingImports]

from flaui.lib.exceptions import handle_csharp_exceptions


class TypeCast:
    """A class that provides methods to convert C# objects to Python objects"""

    @staticmethod
    def py_list(raw: Any) -> List[Any]:
        """Converts C# Lists to Python lists

        :param raw: Raw C# list object
        :return: Converted Python List object
        """
        return raw if isinstance(raw, list) else list(map(lambda x: x, raw))

    @staticmethod
    def py_dict(raw: Any) -> Dict[Any, Any]:
        """Converts C# Dict to Python Dict

        :param raw: Raw C# Dict object
        :return: Converted Python Dict object
        """
        return raw if isinstance(raw, dict) else {_.Key: _.Value for _ in raw.GetEnumerator()}

    @staticmethod
    @handle_csharp_exceptions
    def cs_timespan(value: Any) -> Any:
        """Converts a Python duration to a C# TimeSpan object

        :param value: Time in milliseconds (``int``/``float``), a :class:`datetime.timedelta`, or an
            existing C# ``TimeSpan`` (returned unchanged).
        :return: TimeSpan object from C# System
        """
        if value is None or isinstance(value, TimeSpan):
            return value
        if isinstance(value, timedelta):
            value = value.total_seconds() * 1000

        return TimeSpan.FromMilliseconds(value)

    @staticmethod
    def py_timespan_ms(value: Any) -> Any:
        """Converts a C# TimeSpan to whole Python milliseconds

        :param value: A C# ``System.TimeSpan`` (``None`` is passed through).
        :return: The duration in milliseconds as an ``int``.
        """
        if value is None:
            return None
        return int(value.TotalMilliseconds)

    @staticmethod
    @handle_csharp_exceptions
    def cs_datetime(value: date) -> CSDateTime:
        """Parses Python date as C# Datetime object

        :param value: Python date
        :return: Equivalent C# ``System.DateTime``
        """
        return CSDateTime.Parse(arrow.get(value).strftime("%Y-%m-%d"))
