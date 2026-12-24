"""Unit tests for boundary conversions of identifiers, enums and TimeSpans (GH-85 batch 4)."""

from datetime import timedelta
from unittest.mock import MagicMock, patch

from FlaUI.Core.Definitions import OrientationType as CSOrientation  # type: ignore
from FlaUI.Core.Identifiers import PatternId as CSPatternId, PropertyId as CSPropertyId  # type: ignore
from System import TimeSpan  # type: ignore

import flaui.core.automation_elements as elements_module
from flaui.core.automation_elements import AutomationElement, AutomationProperty, ComboBox
from flaui.core.cache_request import CacheRequest
from flaui.core.condition_factory import TrueCondition
from flaui.core.definitions import AutomationElementMode, OrientationType, TreeScope
from flaui.core.identifiers import PatternId, PropertyId, TextAttributeId
from flaui.core.patterns.item_container_pattern import ItemContainerPattern
from flaui.core.text_range import TextRange
from flaui.core.tools import AccessibilityTextResolver
from flaui.core.windows_api import AccessibilityRole, AccessibilityState
from flaui.lib.collections import TypeCast

CS_NAME = CSPropertyId(30005, "Name")
CS_INVOKE = CSPatternId(10000, "Invoke", None)


class TestTimeSpanHelpers:
    """``TypeCast`` converts durations in both directions."""

    def test_cs_timespan_accepts_ms_timedelta_and_timespan(self) -> None:
        """Milliseconds, ``timedelta`` and ``TimeSpan`` all yield the same ``TimeSpan``."""
        expected = TimeSpan.FromMilliseconds(1500)
        assert TypeCast.cs_timespan(1500) == expected
        assert TypeCast.cs_timespan(timedelta(milliseconds=1500)) == expected
        assert TypeCast.cs_timespan(expected) == expected
        assert TypeCast.cs_timespan(None) is None

    def test_py_timespan_ms(self) -> None:
        """A ``TimeSpan`` becomes whole milliseconds."""
        assert TypeCast.py_timespan_ms(TimeSpan.FromSeconds(2)) == 2000
        assert TypeCast.py_timespan_ms(None) is None


class TestCacheRequestConversions:
    """A-4 and R-14: the cache request returns Python enums, conditions and identifiers."""

    def test_enum_getters_return_python_enums(self) -> None:
        """``tree_scope`` and ``automation_element_mode`` return the Python enums."""
        request = CacheRequest()
        request.tree_scope = TreeScope.Subtree
        request.automation_element_mode = AutomationElementMode.None_

        assert request.tree_scope is TreeScope.Subtree
        assert request.automation_element_mode is AutomationElementMode.None_

    def test_tree_filter_round_trip(self) -> None:
        """The filter reads as a Python condition and accepts one back."""
        request = CacheRequest()
        assert isinstance(request.tree_filter, TrueCondition)
        request.tree_filter = TrueCondition(cs_condition=request.tree_filter.cs_condition)
        assert isinstance(request.tree_filter, TrueCondition)

    def test_patterns_and_properties_are_wrapped(self) -> None:
        """Registered identifiers are returned as wrapper lists."""
        request = CacheRequest()
        request.add(CS_NAME)
        request.add(CS_INVOKE)

        assert request.properties == [PropertyId(raw=CS_NAME)]
        assert request.patterns == [PatternId(raw=CS_INVOKE)]

    def test_force_no_cache_is_a_context_manager(self) -> None:
        """``force_no_cache`` works in a ``with`` block."""
        with CacheRequest.force_no_cache():
            pass


class TestElementIdentifiers:
    """R-1, R-2, R-4: supported ids are wrapped and accepted either wrapped or raw."""

    def test_supported_lists_are_wrapped(self) -> None:
        """The three ``get_supported_*`` methods return wrapper lists."""
        raw = MagicMock()
        raw.GetSupportedPatterns.return_value = [CS_INVOKE]
        raw.GetSupportedPatternsDirect.return_value = [CS_INVOKE]
        raw.GetSupportedPropertiesDirect.return_value = [CS_NAME]
        element = AutomationElement(raw_element=raw)

        assert element.get_supported_patterns() == [PatternId(raw=CS_INVOKE)]
        assert element.get_supported_patterns_direct() == [PatternId(raw=CS_INVOKE)]
        assert element.get_supported_properties_direct() == [PropertyId(raw=CS_NAME)]

    def test_id_arguments_accept_wrapper_or_raw(self) -> None:
        """Wrappers are unwrapped before reaching C#; raw ids pass through."""
        raw = MagicMock()
        element = AutomationElement(raw_element=raw)

        element.is_pattern_supported(PatternId(raw=CS_INVOKE))
        raw.IsPatternSupported.assert_called_with(CS_INVOKE)
        element.is_pattern_supported_direct(CS_INVOKE)
        raw.IsPatternSupportedDirect.assert_called_with(CS_INVOKE)
        element.is_property_supported_direct(PropertyId(raw=CS_NAME))
        raw.IsPropertySupportedDirect.assert_called_with(CS_NAME)
        element.get_current_metadata_value(PropertyId(raw=CS_NAME), 3)
        raw.GetCurrentMetadataValue.assert_called_with(CS_NAME, 3)

    def test_find_item_by_property_accepts_wrapper(self) -> None:
        """``ItemContainerPattern.find_item_by_property`` unwraps the id."""
        raw = MagicMock()
        raw.FindItemByProperty.return_value = None
        ItemContainerPattern(raw_pattern=raw).find_item_by_property(None, PropertyId(raw=CS_NAME), "x")
        raw.FindItemByProperty.assert_called_with(None, CS_NAME, "x")

    def test_cached_children_and_parent_are_wrapped(self) -> None:
        """Cached relatives come back as ``AutomationElement`` wrappers."""
        child, parent = MagicMock(), MagicMock()
        raw = MagicMock()
        raw.CachedChildren = [child]
        raw.CachedParent = parent
        element = AutomationElement(raw_element=raw)

        assert [c.raw_element for c in element.cached_children] == [child]
        cached_parent = element.cached_parent
        assert cached_parent is not None and cached_parent.raw_element is parent
        raw.CachedParent = None
        assert element.cached_parent is None


class TestComboBoxAnimationDuration:
    """R-5: ``animation_duration`` is int milliseconds, matching its setter."""

    def test_round_trip(self) -> None:
        """Read in ms; set from ms, ``timedelta`` or ``TimeSpan``."""
        raw = MagicMock()
        raw.AnimationDuration = TimeSpan.FromMilliseconds(250)
        combo = ComboBox(raw_element=raw)

        assert combo.animation_duration == 250
        combo.animation_duration = timedelta(milliseconds=400)
        assert raw.AnimationDuration == TimeSpan.FromMilliseconds(400)
        combo.animation_duration = TimeSpan.FromMilliseconds(120)
        assert raw.AnimationDuration == TimeSpan.FromMilliseconds(120)


class TestAutomationProperty:
    """A-5, R-9, R-10: ``AutomationProperty`` converts ids and values."""

    def test_property_id_is_wrapper(self) -> None:
        """``property_id`` returns the ``PropertyId`` wrapper."""
        raw = MagicMock()
        raw.PropertyId = CS_NAME
        prop_id = AutomationProperty(raw_property=raw).property_id

        assert prop_id == PropertyId(raw=CS_NAME)
        assert prop_id.id == 30005

    def test_try_get_value_casts_value(self) -> None:
        """``try_get_value`` runs the value through ``cast_to_py_wrapper``."""
        raw = MagicMock()
        raw.TryGetValue.return_value = (True, CSOrientation.Vertical)

        assert AutomationProperty(raw_property=raw).try_get_value() == (True, OrientationType.Vertical)

    def test_cast_wraps_automation_element(self) -> None:
        """C# automation elements become ``AutomationElement`` wrappers."""
        fake = MagicMock()
        with patch.object(elements_module, "CSAutomationElement", type(fake)):
            result = AutomationProperty.cast_to_py_wrapper(fake)
        assert isinstance(result, AutomationElement)
        assert result.raw_element is fake


class TestTextRangeAttribute:
    """R-13: text attribute values are converted and ids accept wrappers."""

    def test_get_attribute_value_casts(self) -> None:
        """The value is cast and a wrapped attribute id is unwrapped."""
        raw = MagicMock()
        raw.GetAttributeValue.return_value = CSOrientation.Horizontal
        attribute = MagicMock()

        value = TextRange(raw_text_range=raw).get_attribute_value(TextAttributeId(raw=attribute))
        assert value is OrientationType.Horizontal
        raw.GetAttributeValue.assert_called_with(attribute)


class TestAccessibilityTextResolver:
    """T-13: roles/states accept Python enums and raw ints."""

    def test_role_text_enum_and_int_agree(self) -> None:
        """The enum member and its integer give the same text."""
        by_enum = AccessibilityTextResolver.get_role_text(AccessibilityRole.ROLE_SYSTEM_PUSHBUTTON)
        assert by_enum == "push button"
        assert AccessibilityTextResolver.get_role_text(43) == by_enum

    def test_state_text_enum_and_int_agree(self) -> None:
        """The enum member and its integer give the same text."""
        by_enum = AccessibilityTextResolver.get_state_text(AccessibilityState.STATE_SYSTEM_FOCUSED)
        assert by_enum == "focused"
        assert AccessibilityTextResolver.get_state_text(0x4) == by_enum
        assert AccessibilityTextResolver.get_state_bit_text(AccessibilityState.STATE_SYSTEM_FOCUSED) == "focused"
