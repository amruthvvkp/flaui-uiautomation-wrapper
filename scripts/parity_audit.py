"""Audit FlaUI C# API parity against the Python wrapper.

Reflects over the bundled FlaUI DLLs (``FlaUI.Core``, ``FlaUI.UIA2``, ``FlaUI.UIA3``) to
enumerate every public type and member, then introspects the ``flaui`` Python package to
determine what is wrapped. Emits a Markdown parity map to ``docs/parity.md``.

The audit is version-exact to the DLLs we ship (currently FlaUI 5.0). Re-run whenever the
bundled binaries change::

    uv run python scripts/parity_audit.py

C#-to-Python member matching uses the project's naming convention (PascalCase ->
snake_case). A type counts as *covered* when a Python class of the same name exists,
*partial* when some of its public members are missing, *by design* when it needs no Python class
(``BY_DESIGN``), and *missing* otherwise. The result is a planning aid, not a strict gate -- intentional omissions (e.g.
``CustomNavigation``, GH-121) are expected and annotated in the generated doc.
"""

from __future__ import annotations

import importlib
import inspect
import pkgutil
import re
from dataclasses import dataclass, field
from pathlib import Path
import sys
from typing import Dict, List, Optional, Set

# isort: off  -- the bridge MUST load the C# DLLs before any C# type is touched.
from flaui.lib.pythonnet_bridge import setup_pythonnet_bridge

setup_pythonnet_bridge()

import flaui  # noqa: E402  Python package we audit against
from System import AppDomain  # noqa: E402  pyright: ignore[reportMissingImports]
from System.Reflection import BindingFlags  # noqa: E402  pyright: ignore[reportMissingImports]

# isort: on

# Public, instance-level, declared-on-this-type members only. Inherited members (e.g. the
# AutomationElement base surface) are reported once on the base type, not on every subclass.
_DECLARED_PUBLIC = (
    BindingFlags.Public | BindingFlags.Instance | BindingFlags.DeclaredOnly
)

ROOT = Path(__file__).resolve().parent.parent
OUTPUT_MD = ROOT / "docs" / "parity.md"

TARGET_ASSEMBLIES = ("FlaUI.Core", "FlaUI.UIA2", "FlaUI.UIA3")

# C# members that have no meaningful Python counterpart (object plumbing / operators).
IGNORED_MEMBERS = {
    "ToString",
    "Equals",
    "GetHashCode",
    "GetType",
    "Finalize",
    "MemberwiseClone",
    "GetObjectData",  # .NET serialization
}

_CAMEL_BOUNDARY_1 = re.compile(r"(.)([A-Z][a-z]+)")
_CAMEL_BOUNDARY_2 = re.compile(r"([a-z0-9])([A-Z])")


def to_snake_case(name: str) -> str:
    """Convert a C# PascalCase identifier to the wrapper's snake_case convention.

    :param name: C# member or type name.
    :return: snake_case form (e.g. ``BoundingRectangle`` -> ``bounding_rectangle``).
    """
    interim = _CAMEL_BOUNDARY_1.sub(r"\1_\2", name)
    return _CAMEL_BOUNDARY_2.sub(r"\1_\2", interim).lower()


@dataclass
class CsType:
    """A public C# type and the public members declared on it."""

    assembly: str
    namespace: str
    name: str
    kind: str  # "class" | "interface" | "enum" | "struct"
    members: Set[str] = field(default_factory=set)

    @property
    def folder(self) -> str:
        """Return the leaf namespace segment, mirroring the C# source folder layout."""
        return self.namespace.split(".")[-1] if self.namespace else "(root)"


@dataclass
class PyClass:
    """A Python class discovered in the ``flaui`` package."""

    name: str
    module: str
    members: Set[str] = field(default_factory=set)


def collect_csharp_types() -> List[CsType]:
    """Reflect over the loaded FlaUI assemblies and collect public types/members.

    :return: List of :class:`CsType`, one per public exported type.
    """
    types: List[CsType] = []
    assemblies = {
        asm.GetName().Name: asm
        for asm in AppDomain.CurrentDomain.GetAssemblies()
        if asm.GetName().Name in TARGET_ASSEMBLIES
    }
    for asm_name in TARGET_ASSEMBLIES:
        asm = assemblies.get(asm_name)
        if asm is None:
            print(f"WARNING: assembly {asm_name} not loaded", file=sys.stderr)
            continue
        for t in asm.GetExportedTypes():
            if t.IsNested or (t.Name and t.Name.startswith("<")):
                continue
            kind = (
                "enum"
                if t.IsEnum
                else "interface"
                if t.IsInterface
                else "struct"
                if t.IsValueType
                else "class"
            )
            members: Set[str] = set()
            if not t.IsEnum:
                for m in t.GetMethods(_DECLARED_PUBLIC):
                    if m.IsSpecialName:  # property/event accessors, operators
                        continue
                    if m.Name in IGNORED_MEMBERS:
                        continue
                    members.add(m.Name)
                for p in t.GetProperties(_DECLARED_PUBLIC):
                    members.add(p.Name)
            types.append(
                CsType(
                    assembly=asm_name,
                    namespace=t.Namespace or "",
                    name=t.Name,
                    kind=kind,
                    members=members,
                )
            )
    return types


def collect_python_classes() -> Dict[str, PyClass]:
    """Walk the ``flaui`` package and index every class by name.

    :return: Mapping of class name -> :class:`PyClass`. Later definitions win on name
        collision, which is acceptable for a coverage signal.
    """
    classes: Dict[str, PyClass] = {}
    for mod_info in pkgutil.walk_packages(flaui.__path__, prefix="flaui."):
        try:
            module = importlib.import_module(mod_info.name)
        except Exception as err:  # pragma: no cover - defensive against optional deps
            print(f"WARNING: could not import {mod_info.name}: {err}", file=sys.stderr)
            continue
        for _, obj in inspect.getmembers(module, inspect.isclass):
            if not obj.__module__.startswith("flaui"):
                continue
            members = {
                name
                for name, _ in inspect.getmembers(obj)
                if not name.startswith("_")
            }
            members |= set(getattr(obj, "model_fields", {}))  # pydantic fields are not class attributes
            classes[obj.__name__] = PyClass(name=obj.__name__, module=obj.__module__, members=members)
    return classes


# C# names that Python deliberately spells differently, or that have no meaning in Python.
MEMBERS_ELSEWHERE = {
    ("UIA2Automation", "WrapNativeElement"),  # raw COM objects
    ("UIA3Automation", "WrapNativeElement"),
    ("UIA3Automation", "NativeAutomation"),
    *(("UIA3Automation", f"NativeAutomation{version}") for version in range(2, 7)),
    ("ConditionBase", "And"),  # and_() and the & operator
    ("ConditionBase", "Or"),  # or_() and the | operator
    ("ConditionBase", "Not"),  # not_() and the ~ operator
    ("InvokeAutomationElement", "InvokePattern"),  # element.patterns.invoke
    ("ToggleAutomationElement", "TogglePattern"),  # element.patterns.toggle
    ("PropertyId", "SetConverter"),  # value conversion inside FlaUI
    ("TextAttributeId", "SetConverter"),
    ("AutomationElementXPathNavigator", "BaseURI"),  # XML plumbing required by the .NET base class
    ("AutomationElementXPathNavigator", "MoveToFirstNamespace"),
    ("AutomationElementXPathNavigator", "MoveToId"),
    ("AutomationElementXPathNavigator", "MoveToNextNamespace"),
    ("AutomationElementXPathNavigator", "NameTable"),
    ("AutomationElementXPathNavigator", "NamespaceURI"),
    ("AutomationElementXPathNavigator", "Prefix"),
}

# Members every C# pattern class carries for FlaUI's own use.
PATTERN_PLUMBING = {
    "Automation",
    "EventIds",
    "ExtendedNativePattern",
    "FrameworkAutomationElement",
    "NativePattern",
    "PropertyIds",
}

_PATTERN_TYPE = re.compile(r"Pattern(Base`1)?$")
_ID_TABLE = re.compile(r"^(?:I(?=[A-Z]))?(?P<pattern>\w+?)Pattern(?P<kind>PropertyIds|EventIds|EventIdIds)$")


@dataclass(frozen=True)
class Alternative:
    """Why a C# type has no complete Python class, and what to use instead."""

    why: str
    use: str


_WIN32_STRUCT = "Data layout for calls to Windows that FlaUI makes itself."
_WIN32_CALLS = "Declarations of Windows functions that FlaUI calls itself."
_EVENT_HANDLER = "Base class that turns a native callback into a C# one. Python passes a plain function instead."
_LOGGER = "One of FlaUI's log targets. Python's `logging` already provides handlers."
_CSHARP_LOG = "`flaui.core.logging.enable_csharp_logging`, then any `logging` handler"

# Types in FlaUI.Core that need no Python class of their own.
BY_DESIGN: Dict[str, Alternative] = {
    # Core
    "ActionDisposable": Alternative("Runs an action at the end of a C# `using` block.", "a `with` block"),
    "Debug": Alternative(
        "Static helpers. In Python they are module functions.",
        "`flaui.core.debug.details`, `flaui.core.debug.get_xpath_to_element`",
    ),
    "FrameworkAutomationElementBase": Alternative(
        "The backend half of an element. The element classes already expose what it offers.",
        "`element.properties`, `element.patterns`",
    ),
    "IEventLibrary": Alternative(
        "Lists the event ids of a backend. Handed out as the C# object.", "`automation_base.event_library`"
    ),
    "IPatternLibrary": Alternative(
        "Lists the pattern ids of a backend. Handed out as the C# object.",
        "`element.patterns`, or `automation_base.pattern_library` for the ids",
    ),
    "IPropertyLibrary": Alternative(
        "Lists the property ids of a backend. Handed out as the C# object.",
        "`element.properties`, or `automation_base.property_library` for the ids",
    ),
    # Tools
    "Com": Alternative(
        "Wraps COM calls and turns their error codes into exceptions, inside FlaUI.",
        "the exceptions in `flaui.lib.exceptions`",
    ),
    "ExtensionMethods": Alternative(
        "C# adds methods to existing types this way. In Python they are normal methods.",
        "`flaui.lib.system.drawing.Point.distance`, `flaui.lib.system.drawing.Rectangle.center`",
    ),
    "OperatingSystem": Alternative("Windows version checks. Python has its own.", "`sys.getwindowsversion()`"),
    "RetryResult`1": Alternative(
        "Carries a value plus timing details. Python returns the value itself.",
        "the return value of `flaui.core.tools.Retry.while_` and its siblings",
    ),
    "RetrySettings": Alternative(
        "An options object. Python uses keyword arguments.",
        "`timeout=`, `interval=`, `throw_on_timeout=` on `flaui.core.tools.Retry.while_`",
    ),
    "StringFormatter": Alternative("Formats sizes as text for FlaUI's video overlay.", "f-strings"),
    # Infrastructure
    "IPattern": Alternative("Empty marker shared by all patterns.", "`flaui.core.patterns.pattern_base.PatternBase`"),
    "IAutomationElementEventIds": Alternative(
        "Id table for events that belong to every element.", "`automation_base.event_library`"
    ),
    "IAutomationElementEventSubscriber": Alternative(
        "Contract for registering events. The methods are on the element.",
        "`element.register_automation_event` and the other `register_*` methods",
    ),
    "IAutomationElementEventUnsubscriber": Alternative(
        "Contract for removing event handlers. Registering returns a handle that does it.",
        "`flaui.core.event_handlers.EventRegistration.unregister`",
    ),
    "IAutomationElementFinder": Alternative(
        "Contract for searching. The methods are on the element.",
        "`element.find_first`, `element.find_all`",
    ),
    "IAutomationElementPatternAvailabilityPropertyIds": Alternative(
        "Id table for \"is this pattern available\".", "`is_supported` on any pattern, e.g. `element.patterns.toggle`"
    ),
    "IAutomationElementPropertyIds": Alternative(
        "Id table for properties that belong to every element.",
        "`element.properties`, or `automation_base.property_library` for the ids",
    ),
    # Overlay
    "NullOverlayManager": Alternative(
        "Draws nothing. FlaUI's stand-in when overlays are off.", "don't call `element.draw_highlight`"
    ),
    "OverlayRectangleForm": Alternative(
        "The window that forms one edge of a highlight.", "`flaui.core.overlay.OverlayManager.show`"
    ),
    "WinFormsOverlayManager": Alternative(
        "The C# implementation behind the Python class.", "`flaui.core.overlay.OverlayManager`"
    ),
    # Logging
    "ILogger": Alternative("FlaUI's logging contract.", _CSHARP_LOG),
    "Logger": Alternative("Holds FlaUI's current log target.", _CSHARP_LOG),
    "LoggerBase": Alternative("Base class of FlaUI's log targets.", _CSHARP_LOG),
    "LogLevel": Alternative("FlaUI's log levels. Python has its own.", "`logging.DEBUG`, `logging.INFO`, ..."),
    "ConsoleLogger": Alternative(_LOGGER, _CSHARP_LOG),
    "DebugLogger": Alternative(_LOGGER, _CSHARP_LOG),
    "TraceLogger": Alternative(_LOGGER, _CSHARP_LOG),
    "EventLogger": Alternative("Raises an event per message. The Python bridge is built on it.", _CSHARP_LOG),
    "NullLogger": Alternative("Discards messages.", "`flaui.core.logging.disable_csharp_logging`"),
    # Identifiers, elements and pattern elements
    "ConvertibleIdentifierBase": Alternative(
        "Shared base that converts native values, inside FlaUI.",
        "`flaui.core.identifiers.PropertyId`, `flaui.core.identifiers.TextAttributeId`",
    ),
    "AutomationElementExtensions": Alternative(
        "C# adds methods to elements this way. In Python they are normal methods.",
        "`element.as_button` and the other `as_*` methods, `element.draw_highlight`",
    ),
    "MenuItems": Alternative(
        "A list with lookup by name.",
        "`flaui.core.automation_elements.Menu.items` (a `list`), "
        "`flaui.core.automation_elements.Menu.get_item_by_name`",
    ),
    "ExpandCollapseAutomationElement": Alternative(
        "Base class that adds expanding. Python puts the methods on the elements that support it.",
        "`flaui.core.automation_elements.ComboBox.expand`, or `element.patterns.expand_collapse`",
    ),
    # Event handlers
    "ActiveTextPositionChangedEventHandlerBase": Alternative(
        _EVENT_HANDLER, "`element.register_active_text_position_changed_event`"
    ),
    "AutomationEventHandlerBase": Alternative(_EVENT_HANDLER, "`element.register_automation_event`"),
    "ElementEventHandlerBase": Alternative(_EVENT_HANDLER, "the `register_*` methods on the element"),
    "EventHandlerBase": Alternative(_EVENT_HANDLER, "`flaui.core.event_handlers.EventRegistration`"),
    "FocusChangedEventHandlerBase": Alternative(_EVENT_HANDLER, "`automation_base.register_focus_changed_event`"),
    "NotificationEventHandlerBase": Alternative(_EVENT_HANDLER, "`element.register_notification_event`"),
    "PropertyChangedEventHandlerBase": Alternative(_EVENT_HANDLER, "`element.register_property_changed_event`"),
    "StructureChangedEventHandlerBase": Alternative(_EVENT_HANDLER, "`element.register_structure_changed_event`"),
    "TextEditTextChangedEventHandlerBase": Alternative(
        _EVENT_HANDLER, "`element.register_text_edit_text_changed_event_handler`"
    ),
    # Win32
    "INPUT": Alternative(_WIN32_STRUCT, "`flaui.core.input.Mouse`, `flaui.core.input.Keyboard`"),
    "INPUTUNION": Alternative(_WIN32_STRUCT, "`flaui.core.input.Mouse`, `flaui.core.input.Keyboard`"),
    "HARDWAREINPUT": Alternative(_WIN32_STRUCT, "`flaui.core.input.Mouse`, `flaui.core.input.Keyboard`"),
    "MOUSEINPUT": Alternative(_WIN32_STRUCT, "`flaui.core.input.Mouse`"),
    "KEYBDINPUT": Alternative(_WIN32_STRUCT, "`flaui.core.input.Keyboard`"),
    "POINTER_INFO": Alternative(_WIN32_STRUCT, "`flaui.core.input.Touch`"),
    "POINTER_TOUCH_INFO": Alternative(_WIN32_STRUCT, "`flaui.core.input.Touch`"),
    "CURSORINFO": Alternative(_WIN32_STRUCT, "`flaui.core.input.Mouse.position`"),
    "ICONINFO": Alternative(_WIN32_STRUCT, "`flaui.core.capturing.MouseOverlay`"),
    "POINT": Alternative(_WIN32_STRUCT, "`flaui.lib.system.drawing.Point`"),
    "RECT": Alternative(_WIN32_STRUCT, "`flaui.lib.system.drawing.Rectangle`"),
    "COLORREF": Alternative(_WIN32_STRUCT, "`flaui.lib.system.drawing.Color`"),
    "MonitorInfo": Alternative(_WIN32_STRUCT, "`flaui.core.capturing.Capture.screen`"),
    "SYSTEMTIME": Alternative(_WIN32_STRUCT, "`flaui.core.automation_elements.DateTimePicker.selected_date`"),
    "Delegates": Alternative("Callback signatures for Windows functions.", "plain Python functions"),
    "Gdi32": Alternative(_WIN32_CALLS, "`flaui.core.capturing.Capture`, or `ctypes.windll.gdi32`"),
    "Kernel32": Alternative(_WIN32_CALLS, "`ctypes.windll.kernel32`"),
    "Oleacc": Alternative(_WIN32_CALLS, "`flaui.core.tools.AccessibilityTextResolver`"),
    "User32": Alternative(_WIN32_CALLS, "`flaui.core.input.Mouse`, `flaui.core.input.Keyboard`, or `ctypes.windll.user32`"),
    "WindowsApiTools": Alternative("Helpers for the Windows calls above.", "`ctypes`"),
}

# Real gaps: no Python class, or members left out. The C# object still works.
GAPS: Dict[str, Alternative] = {
    "ITextAttributeLibrary": Alternative(
        "Handed out as the C# object, so there is no autocompletion for the attribute names.",
        "`automation_base.text_attribute_library`, with `flaui.core.text_range.TextRange.get_attribute_value`",
    ),
    "ITextRange2": Alternative(
        "Adds one method, `ShowContextMenu`. Not wrapped yet; UIA3 only.",
        "`text_range.raw_text_range.AsTextRange2().ShowContextMenu()`",
    ),
    "ITextRange3": Alternative(
        "Adds cached and bulk reads, which only save time. Not wrapped yet; UIA3 only.",
        "`flaui.core.text_range.TextRange.get_attribute_value`, `flaui.core.text_range.TextRange.get_children`",
    ),
    "ITreeWalker": Alternative(
        "Handed out as the C# object, so results are raw C# elements. Not wrapped yet.",
        "`element.parent`, `element.find_all_children`, or `automation.tree_walker`",
    ),
    "ITreeWalkerFactory": Alternative(
        "Creates the tree walkers above. Handed out as the C# object.", "`automation_base.tree_walker_factory`"
    ),
    "ScrollPatternConstants": Alternative(
        "One constant, `NoScroll`, meaning \"leave this direction alone\". Not wrapped yet.",
        "pass `-1` to `flaui.core.patterns.scroll_pattern.ScrollPattern.set_scroll_percent`",
    ),
    "LegacyIAccessible": Alternative(
        "Everything is wrapped except `GetIAccessible`, which returns a raw COM object.",
        "`element.patterns.legacy_i_accessible`, or for the COM object "
        "`element.raw_element.Patterns.LegacyIAccessible.Pattern.GetIAccessible()`",
    ),
}

# Backend types that are not named after a FlaUI.Core counterpart.
BACKEND: Dict[str, Alternative] = {
    "AutomationElementConverter": Alternative(
        "Converts elements between FlaUI and Windows, inside the backend.", "done for you by every `find_*` method"
    ),
    "ConditionConverter": Alternative(
        "Converts search conditions for Windows, inside the backend.",
        "`flaui.core.condition_factory.ConditionFactory`",
    ),
    "ControlTypeConverter": Alternative(
        "Converts control types from Windows, inside the backend.", "`element.control_type`"
    ),
    "AnnotationTypeConverter": Alternative(
        "Converts annotation types from Windows, inside the backend.", "`element.patterns.annotation`"
    ),
    "LandmarkTypeConverter": Alternative(
        "Converts landmark types from Windows, inside the backend.", "`element.properties`"
    ),
    "StyleTypeConverter": Alternative(
        "Converts style types from Windows, inside the backend.", "`element.patterns.styles`"
    ),
    "TextRangeConverter": Alternative(
        "Converts text ranges between FlaUI and Windows, inside the backend.", "`flaui.core.text_range.TextRange`"
    ),
    "ValueConverter": Alternative(
        "Converts property values from Windows, inside the backend.", "`element.properties`"
    ),
    "CacheRequestExtensions": Alternative(
        "Converts cache requests for Windows, inside the backend.", "`flaui.core.cache_request.CacheRequest`"
    ),
    "PointExtensions": Alternative(
        "Converts points for Windows, inside the backend.", "`flaui.lib.system.drawing.Point`"
    ),
    "RectangleExtensions": Alternative(
        "Converts rectangles from Windows, inside the backend.", "`flaui.lib.system.drawing.Rectangle`"
    ),
    "AutomationObjectIds": Alternative(
        "The backend's list of property, pattern and event ids.",
        "`automation_base.property_library`, `automation_base.event_library`",
    ),
    "TextAttributes": Alternative(
        "The backend's list of text attribute ids.", "`automation_base.text_attribute_library`"
    ),
}


def python_names(cs: CsType) -> List[str]:
    """Return the Python class names that could represent a C# type, best match first.

    :param cs: The C# type.
    :return: The name without its generic suffix, then without an interface ``I`` or a pattern ``Base``.
    """
    name = re.sub(r"`\d+$", "", cs.name)
    names = [name]
    if cs.kind == "interface" and re.match(r"I[A-Z]", name):
        names.append(name[1:])
    if name.endswith("PatternBase"):
        names.append(name.removesuffix("Base"))
    return names


def alternative_for(cs: CsType) -> Optional[Alternative]:
    """Return why a C# type is not fully wrapped and what to use instead.

    :param cs: The C# type.
    :return: The explanation, or ``None`` when nobody has written one yet.
    """
    if table := _ID_TABLE.match(cs.name):
        pattern = table["pattern"]
        if table["kind"] == "PropertyIds":
            return Alternative(
                f"Id table for the {pattern} pattern. Python reads the values directly.",
                f"`element.patterns.{to_snake_case(pattern)}`, or "
                f"`automation_base.property_library.{pattern}` for the ids",
            )
        return Alternative(
            f"Id table for the {pattern} pattern's events.",
            f"`element.register_automation_event` with an id from `automation_base.event_library.{pattern}`",
        )
    if "LegacyIAccessiblePattern" in cs.name:
        return GAPS["LegacyIAccessible"]
    if cs.assembly == "FlaUI.Core":
        return BY_DESIGN.get(cs.name) or GAPS.get(cs.name)
    if cs.name in BACKEND:
        return BACKEND[cs.name]
    backend, base = cs.assembly.removeprefix("FlaUI."), cs.name[len("UIA2") :]
    core = next((known[name] for known in (BY_DESIGN, GAPS) for name in (f"I{base}", f"{base}Base") if name in known), None)
    if base == "TextRange":
        core = Alternative("", "`flaui.core.text_range.TextRange`")
    if core is None:
        return None
    return Alternative(f"The {backend} version of FlaUI.Core's `{_core_name(base)}`. It runs behind the Python API.", core.use)


def _core_name(base: str) -> str:
    """Return the FlaUI.Core type that a backend type implements.

    :param base: The backend type's name without its ``UIA2`` or ``UIA3`` prefix.
    :return: The interface or base class name.
    """
    return f"{base}Base" if f"{base}Base" in BY_DESIGN else f"I{base}"


def classify(cs: CsType, py_classes: Dict[str, PyClass]) -> tuple[str, Optional[PyClass], List[str]]:
    """Classify a C# type's coverage against the Python wrappers.

    :param cs: The C# type under audit.
    :param py_classes: Index of Python classes by name.
    :return: ``(status, matched_py_class, missing_members)`` where status is one of
        ``"covered"``, ``"partial"``, ``"by_design"`` or ``"missing"``.
    """
    py = next((py_classes[name] for name in python_names(cs) if name in py_classes), None)
    if py is None:
        gap = cs.assembly == "FlaUI.Core" and (cs.name in GAPS or alternative_for(cs) is None)
        return ("missing" if gap else "by_design"), None, sorted(cs.members)
    if cs.kind == "enum" or not cs.members:
        return "covered", py, []
    missing = sorted(
        m
        for m in cs.members
        if to_snake_case(m) not in py.members
        and m not in py.members
        and (cs.name, m) not in MEMBERS_ELSEWHERE
        and not (_PATTERN_TYPE.search(cs.name) and m in PATTERN_PLUMBING)
    )
    return ("covered" if not missing else "partial"), py, missing


def build_markdown(cs_types: List[CsType], py_classes: Dict[str, PyClass]) -> str:
    """Render the parity map as Markdown grouped by assembly and namespace folder.

    :param cs_types: All public C# types collected via reflection.
    :param py_classes: Index of Python classes by name.
    :return: Markdown document text.
    """
    rows = [(cs, *classify(cs, py_classes)) for cs in cs_types]
    totals = {"covered": 0, "partial": 0, "by_design": 0, "missing": 0}
    for _, status, _, _ in rows:
        totals[status] += 1
    total = len(rows) or 1

    out: List[str] = [
        "<!-- Auto-generated by scripts/parity_audit.py. Do not edit manually. -->",
        "# FlaUI C# Parity Map",
        "",
        "Generated by reflecting over the bundled FlaUI DLLs and diffing against the `flaui`",
        "Python package. Re-run with `uv run python scripts/parity_audit.py`.",
        "",
        "**Status key:** ✅ covered · 🟡 partial (some public members unwrapped) · ⚪ not needed in Python ·",
        "❌ missing",
        "",
        "## How to read this",
        "",
        "This page lists **every public type** in the three assemblies. Many of them are public only because",
        "FlaUI's own assemblies need to reach them, so a Python class would add nothing. Those are marked ⚪.",
        "Every row that isn't ✅ says why, and what to use instead. The most common reasons:",
        "",
        "- **One pattern, several C# types.** C# splits the Toggle pattern into `ITogglePattern`,",
        "  `TogglePatternBase<T>`, `ITogglePatternPropertyIds` and one implementation per backend. Python has a",
        "  single `TogglePattern`, reached with `element.patterns.toggle`.",
        "- **`FlaUI.UIA2` / `FlaUI.UIA3`** are the two backends behind that API. They still run, through C#;",
        "  you choose one with `UIAutomationTypes`.",
        "- **Win32, COM and logging helpers** are used inside FlaUI, or have a standard Python counterpart.",
        "",
        "In the last column, `element` is any `AutomationElement`, `text_range` is any `TextRange`, `automation` is",
        "your `Automation` object and `automation_base` is `automation.automation_base`.",
        "",
        "🟡 and ❌ are the real gaps. Even those can be reached through the C# object, for example",
        "`element.raw_element`. `CustomNavigation` (GH-121) is not listed, because it exists only in raw COM.",
        "",
        "## Summary",
        "",
        "| Status | Types | % |",
        "| --- | ---: | ---: |",
        f"| ✅ Covered | {totals['covered']} | {totals['covered'] * 100 // total}% |",
        f"| 🟡 Partial | {totals['partial']} | {totals['partial'] * 100 // total}% |",
        f"| ⚪ Not needed | {totals['by_design']} | {totals['by_design'] * 100 // total}% |",
        f"| ❌ Missing | {totals['missing']} | {totals['missing'] * 100 // total}% |",
        f"| **Total** | **{total}** | 100% |",
        "",
    ]

    icon = {"covered": "✅", "partial": "🟡", "by_design": "⚪", "missing": "❌"}
    by_asm: Dict[str, Dict[str, list]] = {}
    for cs, status, py, missing in rows:
        by_asm.setdefault(cs.assembly, {}).setdefault(cs.folder, []).append((cs, status, py, missing))

    for asm in TARGET_ASSEMBLIES:
        folders = by_asm.get(asm)
        if not folders:
            continue
        out.append(f"## {asm}")
        out.append("")
        for folder in sorted(folders):
            out.append(f"### {folder}")
            out.append("")
            out.append("| C# type | Status | Why it isn't fully ported | Use in Python |")
            out.append("| --- | --- | --- | --- |")
            for cs, status, py, missing in sorted(folders[folder], key=lambda r: r[0].name):
                if status == "covered":
                    why, use = "", f"`{py.module}.{py.name}`"
                else:
                    found = alternative_for(cs) or Alternative("Not explained yet.", "the C# object")
                    why, use = found.why, found.use
                    if status == "partial" and not all(m in why for m in missing):
                        why += " Left out: " + ", ".join(f"`{m}`" for m in missing) + "."
                out.append(f"| `{cs.name.split('`')[0]}` | {icon[status]} | {why} | {use} |")
            out.append("")
    return "\n".join(out)


def main() -> int:
    """Generate the parity map and write it to ``docs/parity.md``.

    :return: Process exit code (0 on success).
    """
    cs_types = collect_csharp_types()
    if not cs_types:
        print("No C# types collected -- is the PythonNet bridge working?", file=sys.stderr)
        return 1
    py_classes = collect_python_classes()

    OUTPUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_MD.write_text(build_markdown(cs_types, py_classes), encoding="utf-8")

    covered = sum(1 for cs in cs_types if classify(cs, py_classes)[0] == "covered")
    print(f"Audited {len(cs_types)} public C# types across {', '.join(TARGET_ASSEMBLIES)}.")
    print(f"Python classes indexed: {len(py_classes)}")
    print(f"Covered: {covered}/{len(cs_types)}")
    print(f"Written: {OUTPUT_MD.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
