"""This module provides a wrapper class for System.Drawing namespace objects. It also defines an Enum class KnownColor that specifies the known system colors. Wrapper class for System.Drawing namespace objects"""

from __future__ import annotations

from enum import Enum
from math import sqrt
from typing import Any, List, Optional, Tuple, Union

from pydantic import BaseModel, ConfigDict, Field, field_validator
from System.Drawing import (  # pyright: ignore
    Color as CSColor,
    KnownColor as CSKnownColor,
    Point as CSPoint,
    Rectangle as CSRectangle,
    Size as CSSize,
)


# Reference: https://learn.microsoft.com/en-us/dotnet/api/system.drawing.color?view=net-6.0
# # TODO: Consider integrating PIL.ImageColor as a bridge for Python usage, https://pillow.readthedocs.io/en/stable/_modules/PIL/ImageColor.html
class KnownColor(Enum):
    """Specifies the known system colors"""

    ActiveBorder = CSKnownColor.ActiveBorder
    ActiveCaption = CSKnownColor.ActiveCaption
    ActiveCaptionText = CSKnownColor.ActiveCaptionText
    AliceBlue = CSKnownColor.AliceBlue
    AntiqueWhite = CSKnownColor.AntiqueWhite
    AppWorkspace = CSKnownColor.AppWorkspace
    Aqua = CSKnownColor.Aqua
    Aquamarine = CSKnownColor.Aquamarine
    Azure = CSKnownColor.Azure
    Beige = CSKnownColor.Beige
    Bisque = CSKnownColor.Bisque
    Black = CSKnownColor.Black
    BlanchedAlmond = CSKnownColor.BlanchedAlmond
    Blue = CSKnownColor.Blue
    BlueViolet = CSKnownColor.BlueViolet
    Brown = CSKnownColor.Brown
    BurlyWood = CSKnownColor.BurlyWood
    ButtonFace = CSKnownColor.ButtonFace
    ButtonHighlight = CSKnownColor.ButtonHighlight
    ButtonShadow = CSKnownColor.ButtonShadow
    CadetBlue = CSKnownColor.CadetBlue
    Chartreuse = CSKnownColor.Chartreuse
    Chocolate = CSKnownColor.Chocolate
    CompareTo = CSKnownColor.CompareTo
    Control = CSKnownColor.Control
    ControlDark = CSKnownColor.ControlDark
    ControlDarkDark = CSKnownColor.ControlDarkDark
    ControlLight = CSKnownColor.ControlLight
    ControlLightLight = CSKnownColor.ControlLightLight
    ControlText = CSKnownColor.ControlText
    Coral = CSKnownColor.Coral
    CornflowerBlue = CSKnownColor.CornflowerBlue
    Cornsilk = CSKnownColor.Cornsilk
    Crimson = CSKnownColor.Crimson
    Cyan = CSKnownColor.Cyan
    DarkBlue = CSKnownColor.DarkBlue
    DarkCyan = CSKnownColor.DarkCyan
    DarkGoldenrod = CSKnownColor.DarkGoldenrod
    DarkGray = CSKnownColor.DarkGray
    DarkGreen = CSKnownColor.DarkGreen
    DarkKhaki = CSKnownColor.DarkKhaki
    DarkMagenta = CSKnownColor.DarkMagenta
    DarkOliveGreen = CSKnownColor.DarkOliveGreen
    DarkOrange = CSKnownColor.DarkOrange
    DarkOrchid = CSKnownColor.DarkOrchid
    DarkRed = CSKnownColor.DarkRed
    DarkSalmon = CSKnownColor.DarkSalmon
    DarkSeaGreen = CSKnownColor.DarkSeaGreen
    DarkSlateBlue = CSKnownColor.DarkSlateBlue
    DarkSlateGray = CSKnownColor.DarkSlateGray
    DarkTurquoise = CSKnownColor.DarkTurquoise
    DarkViolet = CSKnownColor.DarkViolet
    DeepPink = CSKnownColor.DeepPink
    DeepSkyBlue = CSKnownColor.DeepSkyBlue
    Desktop = CSKnownColor.Desktop
    DimGray = CSKnownColor.DimGray
    DodgerBlue = CSKnownColor.DodgerBlue
    Equals = CSKnownColor.Equals
    Finalize = CSKnownColor.Finalize
    Firebrick = CSKnownColor.Firebrick
    FloralWhite = CSKnownColor.FloralWhite
    ForestGreen = CSKnownColor.ForestGreen
    Format = CSKnownColor.Format
    Fuchsia = CSKnownColor.Fuchsia
    Gainsboro = CSKnownColor.Gainsboro
    GetHashCode = CSKnownColor.GetHashCode
    GetName = CSKnownColor.GetName
    GetNames = CSKnownColor.GetNames
    GetType = CSKnownColor.GetType
    GetTypeCode = CSKnownColor.GetTypeCode
    GetUnderlyingType = CSKnownColor.GetUnderlyingType
    GetValues = CSKnownColor.GetValues
    GhostWhite = CSKnownColor.GhostWhite
    Gold = CSKnownColor.Gold
    Goldenrod = CSKnownColor.Goldenrod
    GradientActiveCaption = CSKnownColor.GradientActiveCaption
    GradientInactiveCaption = CSKnownColor.GradientInactiveCaption
    Gray = CSKnownColor.Gray
    GrayText = CSKnownColor.GrayText
    Green = CSKnownColor.Green
    GreenYellow = CSKnownColor.GreenYellow
    HasFlag = CSKnownColor.HasFlag
    Highlight = CSKnownColor.Highlight
    HighlightText = CSKnownColor.HighlightText
    Honeydew = CSKnownColor.Honeydew
    HotPink = CSKnownColor.HotPink
    HotTrack = CSKnownColor.HotTrack
    InactiveBorder = CSKnownColor.InactiveBorder
    InactiveCaption = CSKnownColor.InactiveCaption
    InactiveCaptionText = CSKnownColor.InactiveCaptionText
    IndianRed = CSKnownColor.IndianRed
    Indigo = CSKnownColor.Indigo
    Info = CSKnownColor.Info
    InfoText = CSKnownColor.InfoText
    IsDefined = CSKnownColor.IsDefined
    Ivory = CSKnownColor.Ivory
    Khaki = CSKnownColor.Khaki
    Lavender = CSKnownColor.Lavender
    LavenderBlush = CSKnownColor.LavenderBlush
    LawnGreen = CSKnownColor.LawnGreen
    LemonChiffon = CSKnownColor.LemonChiffon
    LightBlue = CSKnownColor.LightBlue
    LightCoral = CSKnownColor.LightCoral
    LightCyan = CSKnownColor.LightCyan
    LightGoldenrodYellow = CSKnownColor.LightGoldenrodYellow
    LightGray = CSKnownColor.LightGray
    LightGreen = CSKnownColor.LightGreen
    LightPink = CSKnownColor.LightPink
    LightSalmon = CSKnownColor.LightSalmon
    LightSeaGreen = CSKnownColor.LightSeaGreen
    LightSkyBlue = CSKnownColor.LightSkyBlue
    LightSlateGray = CSKnownColor.LightSlateGray
    LightSteelBlue = CSKnownColor.LightSteelBlue
    LightYellow = CSKnownColor.LightYellow
    Lime = CSKnownColor.Lime
    LimeGreen = CSKnownColor.LimeGreen
    Linen = CSKnownColor.Linen
    Magenta = CSKnownColor.Magenta
    Maroon = CSKnownColor.Maroon
    MediumAquamarine = CSKnownColor.MediumAquamarine
    MediumBlue = CSKnownColor.MediumBlue
    MediumOrchid = CSKnownColor.MediumOrchid
    MediumPurple = CSKnownColor.MediumPurple
    MediumSeaGreen = CSKnownColor.MediumSeaGreen
    MediumSlateBlue = CSKnownColor.MediumSlateBlue
    MediumSpringGreen = CSKnownColor.MediumSpringGreen
    MediumTurquoise = CSKnownColor.MediumTurquoise
    MediumVioletRed = CSKnownColor.MediumVioletRed
    MemberwiseClone = CSKnownColor.MemberwiseClone
    Menu = CSKnownColor.Menu
    MenuBar = CSKnownColor.MenuBar
    MenuHighlight = CSKnownColor.MenuHighlight
    MenuText = CSKnownColor.MenuText
    MidnightBlue = CSKnownColor.MidnightBlue
    MintCream = CSKnownColor.MintCream
    MistyRose = CSKnownColor.MistyRose
    Moccasin = CSKnownColor.Moccasin
    NavajoWhite = CSKnownColor.NavajoWhite
    Navy = CSKnownColor.Navy
    OldLace = CSKnownColor.OldLace
    Olive = CSKnownColor.Olive
    OliveDrab = CSKnownColor.OliveDrab
    Orange = CSKnownColor.Orange
    OrangeRed = CSKnownColor.OrangeRed
    Orchid = CSKnownColor.Orchid
    Overloads = CSKnownColor.Overloads
    PaleGoldenrod = CSKnownColor.PaleGoldenrod
    PaleGreen = CSKnownColor.PaleGreen
    PaleTurquoise = CSKnownColor.PaleTurquoise
    PaleVioletRed = CSKnownColor.PaleVioletRed
    PapayaWhip = CSKnownColor.PapayaWhip
    Parse = CSKnownColor.Parse
    PeachPuff = CSKnownColor.PeachPuff
    Peru = CSKnownColor.Peru
    Pink = CSKnownColor.Pink
    Plum = CSKnownColor.Plum
    PowderBlue = CSKnownColor.PowderBlue
    Purple = CSKnownColor.Purple
    Red = CSKnownColor.Red
    ReferenceEquals = CSKnownColor.ReferenceEquals
    RosyBrown = CSKnownColor.RosyBrown
    RoyalBlue = CSKnownColor.RoyalBlue
    SaddleBrown = CSKnownColor.SaddleBrown
    Salmon = CSKnownColor.Salmon
    SandyBrown = CSKnownColor.SandyBrown
    ScrollBar = CSKnownColor.ScrollBar
    SeaGreen = CSKnownColor.SeaGreen
    SeaShell = CSKnownColor.SeaShell
    Sienna = CSKnownColor.Sienna
    Silver = CSKnownColor.Silver
    SkyBlue = CSKnownColor.SkyBlue
    SlateBlue = CSKnownColor.SlateBlue
    SlateGray = CSKnownColor.SlateGray
    Snow = CSKnownColor.Snow
    SpringGreen = CSKnownColor.SpringGreen
    SteelBlue = CSKnownColor.SteelBlue
    Tan = CSKnownColor.Tan
    Teal = CSKnownColor.Teal
    Thistle = CSKnownColor.Thistle
    ToObject = CSKnownColor.ToObject
    ToString = CSKnownColor.ToString
    Tomato = CSKnownColor.Tomato
    Transparent = CSKnownColor.Transparent
    TryParse = CSKnownColor.TryParse
    Turquoise = CSKnownColor.Turquoise
    Violet = CSKnownColor.Violet
    Wheat = CSKnownColor.Wheat
    White = CSKnownColor.White
    WhiteSmoke = CSKnownColor.WhiteSmoke
    Window = CSKnownColor.Window
    WindowFrame = CSKnownColor.WindowFrame
    WindowText = CSKnownColor.WindowText
    Yellow = CSKnownColor.Yellow
    YellowGreen = CSKnownColor.YellowGreen


class ColorData(BaseModel):
    """Represents an ARGB (alpha, red, green, blue) System.Drawing.Color color object."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    raw_value: Any = Field(...)

    @property
    def is_named_color(self) -> bool:
        """Gets a value indicating whether this System.Drawing.Color structure is a named
        color or a member of the System.Drawing.KnownColor enumeration.

        :return: True if this System.Drawing.Color was created by using either the System.Drawing.Color.FromName(System.String)
        method or the System.Drawing.Color.FromKnownColor(System.Drawing.KnownColor) method; otherwise, False.
        """
        return self.raw_value.IsNamedColor

    @property
    def is_known_color(self) -> bool:
        """Gets a value indicating whether this System.Drawing.Color structure is a predefined
        color. Predefined colors are represented by the elements of the System.Drawing.KnownColor
        enumeration.

        :return: True if this System.Drawing.Color was created from a predefined color by using
        either the System.Drawing.Color.FromName(System.String) method or the System.Drawing.Color.FromKnownColor(System.Drawing.KnownColor)
        method; otherwise, False.
        """
        return self.raw_value.IsKnownColor

    @property
    def is_empty(self) -> bool:
        """Specifies whether this System.Drawing.Color structure is uninitialized.

        :return: This property returns True if this color is uninitialized; otherwise, False.
        """
        return self.raw_value.IsEmpty

    @property
    def is_system_color(self) -> str:
        """Gets a value indicating whether this System.Drawing.Color structure is a system
        color. A system color is a color that is used in a Windows display element. System
        colors are represented by elements of the System.Drawing.KnownColor enumeration.

        :return: True if this System.Drawing.Color was created from a system color by using either
        the System.Drawing.Color.FromName(System.String) method or the System.Drawing.Color.FromKnownColor(System.Drawing.KnownColor)
        method; otherwise, False.
        """
        return self.raw_value.IsSystemColor

    @property
    def name(self) -> str:
        """Gets the name of this System.Drawing.Color.

        :return: The name of this System.Drawing.Color.
        """
        return self.raw_value.Name

    @property
    def a(self) -> int:
        """Gets the alpha component value of this System.Drawing.Color structure.

        :return: The alpha component value of this System.Drawing.Color.
        """
        return self.raw_value.A

    @property
    def b(self) -> int:
        """Gets the blue component value of this System.Drawing.Color structure.

        :return: The blue component value of this System.Drawing.Color.
        """
        return self.raw_value.B

    @property
    def r(self) -> int:
        """Gets the red component value of this System.Drawing.Color structure.

        :return: The red component value of this System.Drawing.Color.
        """
        return self.raw_value.R

    @property
    def g(self) -> int:
        """Gets the green component value of this System.Drawing.Color structure.

        :return: The green component value of this System.Drawing.Color.
        """
        return self.raw_value.G

    def equals(self, another_color: ColorData) -> bool:
        """Indicates whether the current object is equal to another object of the same type.

        :param another_color: An object to compare with this object.
        :return: True if the current object is equal to other; otherwise, False.
        """
        return self.raw_value.Equals(another_color.raw_value)

    def get_brightness(self) -> float:
        """Gets the hue-saturation-lightness (HSL) lightness value for this System.Drawing.Color
        structure.

        :return: The lightness of this System.Drawing.Color. The lightness ranges from 0.0 through
        1.0, where 0.0 represents black and 1.0 represents white.
        """
        return self.raw_value.GetBrightness()

    def get_hash_code(self) -> int:
        """Returns a hash code for this System.Drawing.Color structure.

        :return: An integer value that specifies the hash code for this System.Drawing.Color.
        """
        return self.raw_value.GetHashCode()

    def get_hue(self) -> float:
        """Gets the hue-saturation-lightness (HSL) hue value, in degrees, for this System.Drawing.Color
        structure.

        :return: The hue, in degrees, of this System.Drawing.Color. The hue is measured in degrees,
        ranging from 0.0 through 360.0, in HSL color space.
        """
        return self.raw_value.GetHashCode()

    def get_saturation(self) -> float:
        """Gets the hue-saturation-lightness (HSL) saturation value for this System.Drawing.Color
        structure.

        :return: The saturation of this System.Drawing.Color. The saturation ranges from 0.0 through
        1.0, where 0.0 is grayscale and 1.0 is the most saturated.
        """
        return self.raw_value.GetSaturation()

    def to_argb(self) -> int:
        """Gets the 32-bit ARGB value of this System.Drawing.Color structure.

        :return: The 32-bit ARGB value of this System.Drawing.Color.
        """
        return self.raw_value.ToArgb()

    def to_known_color(self) -> KnownColor:
        """Gets the System.Drawing.KnownColor value of this System.Drawing.Color structure.

        :return: An element of the System.Drawing.KnownColor enumeration, if the System.Drawing.Color
        is created from a predefined color by using either the System.Drawing.Color.FromName(System.String)
        method or the System.Drawing.Color.FromKnownColor(System.Drawing.KnownColor)
        method; otherwise, 0.
        """
        return KnownColor(self.raw_value.ToKnownColor())

    def to_string(self) -> int:
        """Converts this System.Drawing.Color structure to a human-readable string.

        :return: A string that is the name of this System.Drawing.Color, if the System.Drawing.Color
        is created from a predefined color by using either the System.Drawing.Color.FromName(System.String)
        method or the System.Drawing.Color.FromKnownColor(System.Drawing.KnownColor)
        method; otherwise, a string that consists of the ARGB component names and their
        values.
        """
        return self.raw_value.ToString()


# Treating this as an Enum class is resulting in the below error -
# Unhandled Exception: System.ArgumentException: We should never receive instances of other managed types
#    at Python.Runtime.Converter.ToManagedValue(BorrowedReference value, Type obType, Object& result, Boolean setError)
#    at Python.Runtime.MethodBinder.TryConvertArgument(BorrowedReference op, Type parameterType, Object& arg, Boolean& isOut)
#    at Python.Runtime.MethodBinder.TryConvertArguments(ParameterInfo[] pi, Boolean paramsArray, BorrowedReference args, Int32 pyArgCount, Dictionary`2 kwargDict, ArrayList defaultArgList, Int32& outs)
#    at Python.Runtime.MethodBinder.Bind(BorrowedReference inst, BorrowedReference args, Dictionary`2 kwargDict, MethodBase[] methods, Boolean matchGenerics)
#    at Python.Runtime.MethodBinder.Bind(BorrowedReference inst, BorrowedReference args, BorrowedReference kw, MethodBase info, MethodBase[] methodinfo)
#    at Python.Runtime.MethodBinder.Invoke(BorrowedReference inst, BorrowedReference args, BorrowedReference kw, MethodBase info, MethodBase[] methodinfo)
#    at Python.Runtime.MethodObject.Invoke(BorrowedReference target, BorrowedReference args, BorrowedReference kw, MethodBase info)
#    at Python.Runtime.MethodObject.Invoke(BorrowedReference inst, BorrowedReference args, BorrowedReference kw)
#    at Python.Runtime.ClassBase.tp_richcompare(BorrowedReference ob, BorrowedReference other, Int32 op)
class Color:
    """Represents an ARGB (alpha, red, green, blue) color from System.Drawing.Color object"""

    # X11 colour table from https://drafts.csswg.org/css-color-4/, with
    # gray/grey spelling issues fixed.  This is a superset of HTML 4.0
    # colour names used in CSS 1.
    AliceBlue = ColorData(raw_value=CSColor.AliceBlue)
    AntiqueWhite = ColorData(raw_value=CSColor.AntiqueWhite)
    Aqua = ColorData(raw_value=CSColor.Aqua)
    Aquamarine = ColorData(raw_value=CSColor.Aquamarine)
    Azure = ColorData(raw_value=CSColor.Azure)
    Beige = ColorData(raw_value=CSColor.Beige)
    Bisque = ColorData(raw_value=CSColor.Bisque)
    Black = ColorData(raw_value=CSColor.Black)
    BlanchedAlmond = ColorData(raw_value=CSColor.BlanchedAlmond)
    Blue = ColorData(raw_value=CSColor.Blue)
    BlueViolet = ColorData(raw_value=CSColor.BlueViolet)
    Brown = ColorData(raw_value=CSColor.Brown)
    BurlyWood = ColorData(raw_value=CSColor.BurlyWood)
    CadetBlue = ColorData(raw_value=CSColor.CadetBlue)
    Chartreuse = ColorData(raw_value=CSColor.Chartreuse)
    Chocolate = ColorData(raw_value=CSColor.Chocolate)
    Coral = ColorData(raw_value=CSColor.Coral)
    CornflowerBlue = ColorData(raw_value=CSColor.CornflowerBlue)
    Cornsilk = ColorData(raw_value=CSColor.Cornsilk)
    Crimson = ColorData(raw_value=CSColor.Crimson)
    Cyan = ColorData(raw_value=CSColor.Cyan)
    DarkBlue = ColorData(raw_value=CSColor.DarkBlue)
    DarkCyan = ColorData(raw_value=CSColor.DarkCyan)
    DarkGoldenrod = ColorData(raw_value=CSColor.DarkGoldenrod)
    DarkGray = ColorData(raw_value=CSColor.DarkGray)
    DarkGreen = ColorData(raw_value=CSColor.DarkGreen)
    DarkKhaki = ColorData(raw_value=CSColor.DarkKhaki)
    DarkMagenta = ColorData(raw_value=CSColor.DarkMagenta)
    DarkOliveGreen = ColorData(raw_value=CSColor.DarkOliveGreen)
    DarkOrange = ColorData(raw_value=CSColor.DarkOrange)
    DarkOrchid = ColorData(raw_value=CSColor.DarkOrchid)
    DarkRed = ColorData(raw_value=CSColor.DarkRed)
    DarkSalmon = ColorData(raw_value=CSColor.DarkSalmon)
    DarkSeaGreen = ColorData(raw_value=CSColor.DarkSeaGreen)
    DarkSlateBlue = ColorData(raw_value=CSColor.DarkSlateBlue)
    DarkSlateGray = ColorData(raw_value=CSColor.DarkSlateGray)
    DarkTurquoise = ColorData(raw_value=CSColor.DarkTurquoise)
    DarkViolet = ColorData(raw_value=CSColor.DarkViolet)
    DeepPink = ColorData(raw_value=CSColor.DeepPink)
    DeepSkyBlue = ColorData(raw_value=CSColor.DeepSkyBlue)
    DimGray = ColorData(raw_value=CSColor.DimGray)
    DodgerBlue = ColorData(raw_value=CSColor.DodgerBlue)
    Firebrick = ColorData(raw_value=CSColor.Firebrick)
    FloralWhite = ColorData(raw_value=CSColor.FloralWhite)
    ForestGreen = ColorData(raw_value=CSColor.ForestGreen)
    Fuchsia = ColorData(raw_value=CSColor.Fuchsia)
    Gainsboro = ColorData(raw_value=CSColor.Gainsboro)
    GhostWhite = ColorData(raw_value=CSColor.GhostWhite)
    Gold = ColorData(raw_value=CSColor.Gold)
    Goldenrod = ColorData(raw_value=CSColor.Goldenrod)
    Gray = ColorData(raw_value=CSColor.Gray)
    Green = ColorData(raw_value=CSColor.Green)
    GreenYellow = ColorData(raw_value=CSColor.GreenYellow)
    Honeydew = ColorData(raw_value=CSColor.Honeydew)
    HotPink = ColorData(raw_value=CSColor.HotPink)
    IndianRed = ColorData(raw_value=CSColor.IndianRed)
    Indigo = ColorData(raw_value=CSColor.Indigo)
    Ivory = ColorData(raw_value=CSColor.Ivory)
    Khaki = ColorData(raw_value=CSColor.Khaki)
    Lavender = ColorData(raw_value=CSColor.Lavender)
    LavenderBlush = ColorData(raw_value=CSColor.LavenderBlush)
    LawnGreen = ColorData(raw_value=CSColor.LawnGreen)
    LemonChiffon = ColorData(raw_value=CSColor.LemonChiffon)
    LightBlue = ColorData(raw_value=CSColor.LightBlue)
    LightCoral = ColorData(raw_value=CSColor.LightCoral)
    LightCyan = ColorData(raw_value=CSColor.LightCyan)
    LightGoldenrodYellow = ColorData(raw_value=CSColor.LightGoldenrodYellow)
    LightGray = ColorData(raw_value=CSColor.LightGray)
    LightGreen = ColorData(raw_value=CSColor.LightGreen)
    LightPink = ColorData(raw_value=CSColor.LightPink)
    LightSalmon = ColorData(raw_value=CSColor.LightSalmon)
    LightSeaGreen = ColorData(raw_value=CSColor.LightSeaGreen)
    LightSkyBlue = ColorData(raw_value=CSColor.LightSkyBlue)
    LightSlateGray = ColorData(raw_value=CSColor.LightSlateGray)
    LightSteelBlue = ColorData(raw_value=CSColor.LightSteelBlue)
    LightYellow = ColorData(raw_value=CSColor.LightYellow)
    Lime = ColorData(raw_value=CSColor.Lime)
    LimeGreen = ColorData(raw_value=CSColor.LimeGreen)
    Linen = ColorData(raw_value=CSColor.Linen)
    Magenta = ColorData(raw_value=CSColor.Magenta)
    Maroon = ColorData(raw_value=CSColor.Maroon)
    MediumAquamarine = ColorData(raw_value=CSColor.MediumAquamarine)
    MediumBlue = ColorData(raw_value=CSColor.MediumBlue)
    MediumOrchid = ColorData(raw_value=CSColor.MediumOrchid)
    MediumPurple = ColorData(raw_value=CSColor.MediumPurple)
    MediumSeaGreen = ColorData(raw_value=CSColor.MediumSeaGreen)
    MediumSlateBlue = ColorData(raw_value=CSColor.MediumSlateBlue)
    MediumSpringGreen = ColorData(raw_value=CSColor.MediumSpringGreen)
    MediumTurquoise = ColorData(raw_value=CSColor.MediumTurquoise)
    MediumVioletRed = ColorData(raw_value=CSColor.MediumVioletRed)
    MemberwiseClone = ColorData(raw_value=CSColor.MemberwiseClone)
    MidnightBlue = ColorData(raw_value=CSColor.MidnightBlue)
    MintCream = ColorData(raw_value=CSColor.MintCream)
    MistyRose = ColorData(raw_value=CSColor.MistyRose)
    Moccasin = ColorData(raw_value=CSColor.Moccasin)
    NavajoWhite = ColorData(raw_value=CSColor.NavajoWhite)
    Navy = ColorData(raw_value=CSColor.Navy)
    OldLace = ColorData(raw_value=CSColor.OldLace)
    Olive = ColorData(raw_value=CSColor.Olive)
    OliveDrab = ColorData(raw_value=CSColor.OliveDrab)
    Orange = ColorData(raw_value=CSColor.Orange)
    OrangeRed = ColorData(raw_value=CSColor.OrangeRed)
    Orchid = ColorData(raw_value=CSColor.Orchid)
    Overloads = ColorData(raw_value=CSColor.Overloads)
    PaleGoldenrod = ColorData(raw_value=CSColor.PaleGoldenrod)
    PaleGreen = ColorData(raw_value=CSColor.PaleGreen)
    PaleTurquoise = ColorData(raw_value=CSColor.PaleTurquoise)
    PaleVioletRed = ColorData(raw_value=CSColor.PaleVioletRed)
    PapayaWhip = ColorData(raw_value=CSColor.PapayaWhip)
    PeachPuff = ColorData(raw_value=CSColor.PeachPuff)
    Peru = ColorData(raw_value=CSColor.Peru)
    Pink = ColorData(raw_value=CSColor.Pink)
    Plum = ColorData(raw_value=CSColor.Plum)
    PowderBlue = ColorData(raw_value=CSColor.PowderBlue)
    Purple = ColorData(raw_value=CSColor.Purple)
    Red = ColorData(raw_value=CSColor.Red)
    RosyBrown = ColorData(raw_value=CSColor.RosyBrown)
    RoyalBlue = ColorData(raw_value=CSColor.RoyalBlue)
    SaddleBrown = ColorData(raw_value=CSColor.SaddleBrown)
    Salmon = ColorData(raw_value=CSColor.Salmon)
    SandyBrown = ColorData(raw_value=CSColor.SandyBrown)
    SeaGreen = ColorData(raw_value=CSColor.SeaGreen)
    SeaShell = ColorData(raw_value=CSColor.SeaShell)
    Sienna = ColorData(raw_value=CSColor.Sienna)
    Silver = ColorData(raw_value=CSColor.Silver)
    SkyBlue = ColorData(raw_value=CSColor.SkyBlue)
    SlateBlue = ColorData(raw_value=CSColor.SlateBlue)
    SlateGray = ColorData(raw_value=CSColor.SlateGray)
    Snow = ColorData(raw_value=CSColor.Snow)
    SpringGreen = ColorData(raw_value=CSColor.SpringGreen)
    SteelBlue = ColorData(raw_value=CSColor.SteelBlue)
    Tan = ColorData(raw_value=CSColor.Tan)
    Teal = ColorData(raw_value=CSColor.Teal)
    Thistle = ColorData(raw_value=CSColor.Thistle)
    Tomato = ColorData(raw_value=CSColor.Tomato)
    Transparent = ColorData(raw_value=CSColor.Transparent)
    Turquoise = ColorData(raw_value=CSColor.Turquoise)
    Violet = ColorData(raw_value=CSColor.Violet)
    Wheat = ColorData(raw_value=CSColor.Wheat)
    White = ColorData(raw_value=CSColor.White)
    WhiteSmoke = ColorData(raw_value=CSColor.WhiteSmoke)
    Yellow = ColorData(raw_value=CSColor.Yellow)
    YellowGreen = ColorData(raw_value=CSColor.YellowGreen)

    @staticmethod
    def from_argb(
        argb: Optional[int] = None,
        alpha: Optional[int] = None,
        base_color: Optional[ColorData] = None,
        red: Optional[int] = None,
        green: Optional[int] = None,
        blue: Optional[int] = None,
    ) -> ColorData:
        """
        Creates a ColorData object from various input formats matching C# System.Drawing.Color

        :param argb: A value specifying the 32-bit ARGB value, defaults to None
        :param alpha: The alpha component. Valid values are 0 through 255, defaults to None
        :param base_color: The System.Drawing.Color from which to create the new System.Drawing.Color, defaults to None
        :param red: The red component. Valid values are 0 through 255, defaults to None
        :param green: The green component. Valid values are 0 through 255, defaults to None
        :param blue: The blue component. Valid values are 0 through 255, defaults to None
        :raises ValueError: On invalid input combination
        :return: The ColorData object representing the color.
        """

        # Check for valid input combinations
        if all(
            x is not None for x in [alpha, red, green, blue]
        ):  # Check if all components are provided (including None)
            # ARGB with all components provided
            return ColorData(raw_value=CSColor.FromArgb(alpha, red, green, blue))
        if all(x is not None for x in [red, green, blue]) and alpha is None:
            # RGB with implicit alpha 255
            return ColorData(raw_value=CSColor.FromArgb(red, green, blue))
        if alpha is not None and base_color is not None:
            # Set alpha for existing color
            return ColorData(raw_value=CSColor.FromArgb(alpha, base_color.raw_value))
        if argb is not None and any([alpha, red, green, blue]) is False:
            # Single ARGB value
            alpha = (argb >> 24) & 0xFF  # Extract alpha (shift 24 bits and mask with 0xFF)
            red = (argb >> 16) & 0xFF  # Extract red (shift 16 bits and mask with 0xFF)
            green = (argb >> 8) & 0xFF  # Extract green (shift 8 bits and mask with 0xFF)
            blue = argb & 0xFF  # Extract blue (mask with 0xFF)
            return ColorData(raw_value=CSColor.FromArgb(alpha, red, green, blue))
        raise ValueError("Invalid arguments sent as input, cannot create ColorData object.")

    @staticmethod
    def from_known_color(known_color: KnownColor) -> ColorData:
        """Creates a System.Drawing.Color structure from the specified predefined color.

        :param known_color: An element of the System.Drawing.KnownColor enumeration.
        :return: The System.Drawing.Color that this method creates.
        """
        return ColorData(raw_value=CSColor.FromKnownColor(known_color.value))

    @staticmethod
    def from_name(name: str) -> ColorData:
        """Creates a System.Drawing.Color structure from the specified name of a predefined
        color.

        :param name: A string that is the name of a predefined color. Valid names are the same as
        the names of the elements of the System.Drawing.KnownColor enumeration.
        :return: The System.Drawing.Color that this method creates.
        """
        return ColorData(raw_value=CSColor.FromName(name))


def _single_value(value: Any, raw_value: Any) -> Any:
    """Return the one value a wrapper is built from.

    :param value: The positional value.
    :param raw_value: The ``raw_value`` keyword.
    :raises ValueError: When both are given.
    :return: ``value``, unwrapped when it is one of this module's wrappers.
    """
    if raw_value is not None:
        raise ValueError("Pass either one value or raw_value, not both")
    return value


def _unwrap(value: Any, wrapper: type) -> Any:
    """Return the C# value when ``value`` is an instance of ``wrapper``, otherwise ``value`` itself."""
    return value.raw_value if isinstance(value, wrapper) else value


def _from_parts(name: str, raw_value: Any, **parts: Optional[float]) -> Any:
    """Combine constructor parts such as ``x`` and ``y`` into one value, or fall back to ``raw_value``.

    :param name: Class name for the error message.
    :param raw_value: The value to use when no part is given.
    :param parts: The parts by name, in order.
    :raises ValueError: When only some parts are given, or parts are combined with ``raw_value``.
    :return: A tuple of the parts, or ``raw_value``.
    """
    if all(part is None for part in parts.values()):
        return raw_value
    if raw_value is not None:
        raise ValueError(f"Pass either raw_value or {', '.join(parts)}, not both")
    if any(part is None for part in parts.values()):
        raise ValueError(f"{name} needs {', '.join(parts)}")
    return tuple(parts.values())


class Point(BaseModel):
    """Represents a Point object, works with underlying C# System.Drawing.Point object.

    Note that this doesn't handle PointF object and the methods are currently listed only for Point object."""

    model_config = ConfigDict(arbitrary_types_allowed=True, revalidate_instances="always")

    raw_value: Union[int, Tuple[int, int], Tuple[float, float], CSPoint, Size]

    def __init__(self, x: Any = None, y: Optional[float] = None, *, raw_value: Any = None) -> None:
        """Create a point: ``Point(10, 20)``.

        A single positional value is converted instead: an ``(x, y)`` tuple, a C# ``Point``, a :class:`Size` or
        another :class:`Point`.

        :param x: The x-coordinate; floats are rounded. Needs ``y``.
        :param y: The y-coordinate; floats are rounded. Needs ``x``.
        :param raw_value: The value to convert, by keyword. Also accepts a packed ``int``.
        :raises ValueError: When only one coordinate is given, or coordinates are combined with ``raw_value``.
        """
        if y is None and x is not None and not isinstance(x, (int, float)):
            x, raw_value = None, _single_value(x, raw_value)
        super().__init__(raw_value=_from_parts("Point", _unwrap(raw_value, Point), x=x, y=y))

    def __repr__(self) -> str:
        """Return the call that recreates this value."""
        return f"Point({self.x}, {self.y})"

    __str__ = __repr__

    @field_validator("raw_value")
    @classmethod
    def parse_cs_object(cls, v: Union[int, Tuple[int, int], Tuple[float, float], CSPoint, Size]) -> CSPoint:
        """Parses C# Point object from System.Drawing namespace

        :param v: Input value
        :return: Parsed C# object
        """
        if isinstance(v, CSPoint):
            # Always create a new Point object to avoid shared mutable state
            return CSPoint(v.X, v.Y)  # pyright: ignore[reportAttributeAccessIssue]
        if isinstance(v, Size):
            return CSPoint(v.raw_value)

        return CSPoint(v) if isinstance(v, int) else CSPoint(round(v[0]), round(v[1]))

    @property
    def x(self) -> int:
        """Gets x-cordinate of this Point

        :return: x-cordinate of the Point
        """
        return self.raw_value.X  # type: ignore

    @x.setter
    def x(self, value: int) -> None:
        """Sets the x-cordinate of this point

        :param value: Value to set
        """
        self.raw_value.X = value  # type: ignore

    @property
    def y(self) -> int:
        """Gets y-cordinate of this Point

        :return: y-cordinate of the Point
        """
        return self.raw_value.Y  # type: ignore

    @y.setter
    def y(self, value: int) -> None:
        """Sets the y-cordinate of this point

        :param value: Value to set
        """
        self.raw_value.Y = value  # type: ignore

    @property
    def is_empty(self) -> bool:
        """Indicates if the Point object is empty

        :return: Flag True if empty else False
        """
        return self.raw_value.IsEmpty  # type: ignore

    def add(self, point: Point, size: Size) -> Point:
        """Adds the specified Size tot he specified Point

        :param point: The point to add
        :param size: The size to add
        :return: The point that is the result of the addition operation
        """
        return Point(raw_value=self.raw_value.Add(point.raw_value, size.raw_value))  # type: ignore

    def equals(self, other: Point) -> bool:
        """Specifies whether this point instance contains the same coordinates as another point.

        :param other: Value to compare
        :return: True if equal, else False
        """
        return self.raw_value.Equals(other.raw_value)  # type: ignore

    def get_hash_code(self) -> int:
        """Returns a hash code for this Point.

        :return: An integer value that specifies the hash code for this Point.
        """
        return self.raw_value.GetHashCode()  # type: ignore

    def offset(self, x: Optional[int] = None, y: Optional[int] = None, point: Optional[Point] = None) -> None:
        """Translates this Point by the specified amount/specified Point

        :param x: x-coordinate, defaults to None
        :param y: y-coordinate, defaults to None
        :param point: Point object, defaults to None
        """
        if point is None:
            self.raw_value.Offset(x, y)  # type: ignore
        else:
            self.raw_value.Offset(point.raw_value)  # type: ignore

    def subtract(self, point: Point, size: Size) -> Point:
        """Returns the result of subtracting specified Size from the specified Point.

        :param point: Point object
        :param size: Size object
        :return: Subtracted Point object
        """
        return Point(raw_value=self.raw_value.Subtract(point.raw_value, size.raw_value))  # type: ignore

    def to_string(self) -> str:
        """Converts this Point to a human-readable string.

        :return: Point as readable string.
        """
        return self.raw_value.ToString()  # type: ignore

    def __add__(self, other: Size) -> Point:
        """Translates a point by a given Size

        :param other: Size object to add
        :return: A new Point object with the translated coordinates
        """
        if isinstance(other, Size):
            return Point(raw_value=self.raw_value.Add(self.raw_value, other.raw_value))  # type: ignore
        raise TypeError(f"Unsupported operand type(s) for +: 'Point' and '{type(other)}'")

    def __eq__(self, other: object) -> bool:
        """Compares two Point objects for equality

        Accepts any object (matches BaseModel signature) and returns False when the
        other object is not a Point.
        """
        if not isinstance(other, Point):
            return False

        return self.x == other.x and self.y == other.y

    def __ne__(self, other: object) -> bool:
        """Compares two Point objects for inequality

        Accepts any object (matches BaseModel signature).
        """
        return not self == other

    def __sub__(self, other: Size) -> Point:
        """Translates the Point by the negative of the specified Size.

        :param other: Size object to subtract
        :return: A new Point object with the translated coordinates
        """
        if not isinstance(other, Size):
            raise TypeError(f"Unsupported operand type(s) for +: 'Point' and '{type(other)}'")

        return Point(raw_value=(self.x - other.width, self.y - other.height))  # type: ignore

    def to_size(self) -> Size:
        """Explicitly converts the specified Point structure to Size structure

        :return: Size object
        """
        return Size(raw_value=(self.x, self.y))

    def distance(
        self, other_x: Optional[int] = None, other_y: Optional[int] = None, other_point: Optional[Point] = None
    ) -> float:
        """Calculates the distance between two points or the distance between a point and an x/y coordinate pair.

        This is similar to Distance method listed in FlaUI.Core.Tools.ExtensionMethods.

        :param other_x: The x-coordinate of the second point., defaults to None
        :param other_y: The y-coordinate of the second point., defaults to None
        :param other_point: The second point, defaults to None
        :return: Distance calculated
        """
        if other_x is not None and other_y is not None:
            return sqrt((self.x - other_x) ** 2 + (self.y - other_y) ** 2)
        if other_point is not None:
            return sqrt((self.x - other_point.x) ** 2 + (self.y - other_point.y) ** 2)
        raise ValueError(
            "Invalid arguments passed to measure distance, you need to pass x-coordinate & y-coordinate or Point object"
        )


class Size(BaseModel):
    """Represents a Size object, works with underlying C# System.Drawing.Size object. Stores an ordered pair of integers, which specify a Height and Width.

    Note, this does not utilize SizeF object, just works with Size object.
    """

    model_config = ConfigDict(arbitrary_types_allowed=True)

    raw_value: Union[Tuple[int, int], Tuple[float, float], Point, CSSize]

    def __init__(self, width: Any = None, height: Optional[float] = None, *, raw_value: Any = None) -> None:
        """Create a size: ``Size(30, 40)``.

        A single positional value is converted instead: a ``(width, height)`` tuple, a C# ``Size``, a
        :class:`Point` or another :class:`Size`.

        :param width: The width; floats are rounded. Needs ``height``.
        :param height: The height; floats are rounded. Needs ``width``.
        :param raw_value: The value to convert, by keyword.
        :raises ValueError: When only one part is given, or parts are combined with ``raw_value``.
        """
        if height is None and width is not None and not isinstance(width, (int, float)):
            width, raw_value = None, _single_value(width, raw_value)
        super().__init__(raw_value=_from_parts("Size", _unwrap(raw_value, Size), width=width, height=height))

    def __repr__(self) -> str:
        """Return the call that recreates this value."""
        return f"Size({self.width}, {self.height})"

    __str__ = __repr__

    @field_validator("raw_value")
    @classmethod
    def parse_cs_object(cls, v: Union[Tuple[int, int], Tuple[float, float], Point, CSSize]) -> CSSize:
        """Parses C# Size object from System.Drawing namespace

        :param v: Input value
        :return: Parsed C# object
        """
        if isinstance(v, CSSize):
            return v

        return CSSize(v.raw_value) if isinstance(v, Point) else CSSize(round(v[0]), round(v[1]))

    @property
    def height(self) -> int:
        """Gets vertical component of this Size

        :return: Vertical component of the Size
        """
        return self.raw_value.Height  # type: ignore

    @height.setter
    def height(self, value: int) -> None:
        """Sets the vertical component of this size

        :param value: Value to set
        """
        self.raw_value.Height = value  # type: ignore

    @property
    def width(self) -> int:
        """Gets horizontal component of this Size

        :return: horizontal component of the Size
        """
        return self.raw_value.Width  # type: ignore

    @width.setter
    def width(self, value: int) -> None:
        """Sets the horizontal component of this size

        :param value: Value to set
        """
        self.raw_value.Width = value  # type: ignore

    @property
    def is_empty(self) -> bool:
        """Indicates if the Size object is empty

        :return: Flag True if empty else False
        """
        return self.raw_value.IsEmpty  # type: ignore

    def add(self, other: Size) -> Size:
        """Adds the specified Size tot he specified Size

        :param other: The size to add
        :return: The size that is the result of the addition operation
        """
        return Size(raw_value=self.raw_value.Add(self.raw_value, other.raw_value))  # type: ignore

    def equals(self, other: Size) -> bool:
        """Specifies whether this size instance contains the same coordinates as another size.

        :param other: Value to compare
        :return: True if equal, else False
        """
        return self.raw_value.Equals(other.raw_value)  # type: ignore

    def get_hash_code(self) -> int:
        """Returns a hash code for this Size.

        :return: An integer value that specifies the hash code for this Size.
        """
        return self.raw_value.GetHashCode()  # type: ignore

    def subtract(self, other: Size) -> Size:
        """Returns the result of subtracting specified Size from the specified Size.

        :param other: Size object
        :return: Subtracted Size object
        """
        return Size(raw_value=self.raw_value.Subtract(self.raw_value, other.raw_value))  # type: ignore

    def to_string(self) -> str:
        """Converts this Size to a human-readable string.

        :return: Size as readable string.
        """
        return self.raw_value.ToString()  # type: ignore

    def __add__(self, other: CSSize) -> Size:
        """Translates a size by a given Size

        :param other: Size object to add
        :return: A new Size object with the translated coordinates
        """
        if not isinstance(other, CSSize):
            raise TypeError(f"Unsupported operand type(s) for +: 'Size' and '{type(other)}'")

        return Size(raw_value=self.raw_value.Add(self.raw_value, other))  # type: ignore

    def __eq__(self, other: object) -> bool:
        """Compares two Size objects for equality

        Accepts any object (matches BaseModel signature) and returns False when the
        other object is not a Size.
        """
        if not isinstance(other, Size):
            return False

        return self.width == other.width and self.height == other.height

    def __ne__(self, other: object) -> bool:
        """Compares two Size objects for inequality

        Accepts any object (matches BaseModel signature).
        """
        return not self == other

    def __sub__(self, other: CSSize) -> Size:
        """Translates the Size by the negative of the specified Size.

        :param other: Size object to subtract
        :return: A new Size object with the translated coordinates
        """
        if not isinstance(other, CSSize):
            raise TypeError(f"Unsupported operand type(s) for +: 'Size' and '{type(other)}'")

        return Size(raw_value=(self.width - other.Width, self.height - other.Height))  # type: ignore

    def to_point(self) -> Point:
        """Explicitly converts Size structure to Point structure

        :return: Parsed Point object
        """
        return Point(raw_value=(self.width, self.height))


class Rectangle(BaseModel):
    """Represents a Rectangle object, works with underlying C# System.Drawing.Rectangle object.

    Note that this doesn't handle RectangleF object and the methods are currently listed only for Rectangle object."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    raw_value: Union[List[int], Tuple[Point, Size], CSRectangle]

    def __init__(
        self,
        x: Any = None,
        y: Any = None,
        width: Optional[float] = None,
        height: Optional[float] = None,
        *,
        raw_value: Any = None,
    ) -> None:
        """Create a rectangle: ``Rectangle(10, 20, 30, 40)`` or ``Rectangle(Point(10, 20), Size(30, 40))``.

        A single positional value is converted instead: an ``[x, y, width, height]`` list, a C# ``Rectangle`` or
        another :class:`Rectangle`.

        :param x: The left edge; floats are rounded. Needs ``y``, ``width`` and ``height``.
        :param y: The top edge; floats are rounded.
        :param width: The width; floats are rounded.
        :param height: The height; floats are rounded.
        :param raw_value: The value to convert, by keyword.
        :raises ValueError: When only some parts are given, or parts are combined with ``raw_value``.
        """
        if isinstance(x, Point) and isinstance(y, Size) and width is None and height is None:
            x, y, raw_value = None, None, _single_value((x, y), raw_value)
        elif y is None and width is None and height is None and x is not None and not isinstance(x, (int, float)):
            x, raw_value = None, _single_value(x, raw_value)
        value = _from_parts("Rectangle", raw_value, x=x, y=y, width=width, height=height)
        if value is not raw_value:
            value = [round(part) for part in value]
        super().__init__(raw_value=_unwrap(value, Rectangle))

    def __repr__(self) -> str:
        """Return the call that recreates this value."""
        return f"Rectangle({self.x}, {self.y}, {self.width}, {self.height})"

    __str__ = __repr__

    @field_validator("raw_value")
    @classmethod
    def parse_cs_object(cls, v: Union[List[int], Tuple[Point, Size], CSRectangle]) -> CSPoint:
        """Parses C# Rectangle object from System.Drawing namespace

        :param v: Input value
        :return: Parsed C# object
        """
        if isinstance(v, CSRectangle):
            return v
        if isinstance(v, List) and len(v) == 4:
            return CSRectangle(*v)
        if isinstance(v, (List, Tuple)) and (len(v) == 2 and isinstance(v[0], Point) and isinstance(v[1], Size)):
            return CSRectangle(v[0].raw_value, v[1].raw_value)

        raise ValueError(f"Unable to parse input value to Rectable C# object, invalid input - {v}")

    @property
    def bottom(self) -> int:
        """Gets the y-coordinate that is the sum of the Y and Height property values of this Rectangle structure.

        :return: Parsed value
        """
        return self.raw_value.Bottom  # type: ignore

    @property
    def height(self) -> int:
        """Gets vertical component of this Size

        :return: Vertical component of the Size
        """
        return self.raw_value.Height  # type: ignore

    @height.setter
    def height(self, value: int) -> None:
        """Sets the vertical component of this size

        :param value: Value to set
        """
        self.raw_value.Height = value  # type: ignore

    @property
    def is_empty(self) -> bool:
        """Indicates if the Point object is empty

        :return: Flag True if empty else False
        """
        return self.raw_value.IsEmpty  # type: ignore

    @property
    def left(self) -> int:
        """Gets the x-coordinate of the left edge of this Rectangle structure.

        :return: X-coordinate
        """
        return self.raw_value.Left  # type: ignore

    @property
    def location(self) -> Point:
        """Gets or sets the coordinates of the upper-left corner of this Rectangle structure.

        :return: Point object
        """
        return Point(raw_value=self.raw_value.Location)  # type: ignore

    @property
    def right(self) -> int:
        """Gets the x-coordinate that is the sum of X and Width property values of this Rectangle structure.

        :return: X-coordinate
        """
        return self.raw_value.Right  # type: ignore

    @property
    def size(self) -> Size:
        """Gets the size of this Rectangle.

        :return: Size objects
        """
        return Size(raw_value=self.raw_value.Size)  # type: ignore

    @size.setter
    def size(self, value: Size) -> None:
        """Sets the size of this Rectangle.

        :param value: Value of size to set
        """
        self.raw_value.Size = value.raw_value  # type: ignore

    @property
    def top(self) -> int:
        """Gets the y-coordinate of the top edge of this Rectangle structure.

        :return: Y-coordinate
        """
        return self.raw_value.Top  # type: ignore

    @property
    def width(self) -> int:
        """Gets the width of this Rectangle structure.

        :return: Width value
        """
        return self.raw_value.Width  # type: ignore

    @width.setter
    def width(self, value: int) -> None:
        """Sets the width of this Rectangle structure.

        :param value: Value to set
        """
        self.raw_value.Width = value  # type: ignore

    @property
    def x(self) -> int:
        """Gets the x of this Rectangle structure.

        :return: X value
        """
        return self.raw_value.X  # type: ignore

    @x.setter
    def x(self, value: int) -> None:
        """Sets the x of this Rectangle structure.

        :param value: Value to set
        """
        self.raw_value.X = value  # type: ignore

    @property
    def y(self) -> int:
        """Gets the y of this Rectangle structure.

        :return: Y value
        """
        return self.raw_value.Y  # type: ignore

    @y.setter
    def y(self, value: int) -> None:
        """Sets the y of this Rectangle structure.

        :param value: Value to set
        """
        self.raw_value.Y = value  # type: ignore

    def contains(self, other: Union[Tuple[int, int], Point]) -> bool:
        """Determines if the specified point is contained within this Rectangle structure.

        :param other: Value to compare
        :return: True if it contains, else False
        """
        return (
            self.raw_value.Contains(other.raw_value)  # type: ignore
            if isinstance(other, (Point, Rectangle))
            else self.raw_value.Contains(other[0], other[1])  # type: ignore
        )

    def equals(self, other: Rectangle) -> bool:
        """Specifies whether this Rectangle instance contains the same coordinates as another point.

        :param other: Value to compare
        :return: True if equal, else False
        """
        return self.raw_value.Equals(other.raw_value)  # type: ignore

    def from_ltrb(self, value: List[int]) -> Rectangle:
        """Creates a Rectangle structure with the specified edge locations.

        :param value: Value to set
        :return: Rectangle object
        """
        if not len(value) == 4:
            raise ValueError(
                f"The input values have to be a list of 4 integers to create a Rectangle structure, current input - {value}"
            )

        return Rectangle(raw_value=self.raw_value.FromLTRB(*value))  # type: ignore

    def get_hash_code(self) -> int:
        """Returns a hash code for this Rectangle.

        :return: An integer value that specifies the hash code for this Rectangle.
        """
        return self.raw_value.GetHashCode()  # type: ignore

    def inflate(self, value: Tuple[int, int]) -> Rectangle:
        """Enlarges this Rectangle by the specified amount.

        :param value: Value to enlarge
        :return: Enlarged Rectangle
        """
        # ``Rectangle.Inflate(int, int)`` is the void *instance* overload that mutates in place;
        # use the static ``Rectangle.Inflate(rect, x, y)`` overload to return a new Rectangle.
        return Rectangle(raw_value=CSRectangle.Inflate(self.raw_value, value[0], value[1]))  # type: ignore

    def intersect(self, other: Union[Rectangle, Tuple[Rectangle, Rectangle]]) -> Rectangle:
        """Replaces this Rectangle with the intersection of itself and the specified Rectangle.
        Returns a third Rectangle structure that represents the intersection of two other Rectangle structures. If there is no intersection, an empty Rectangle is returned.

        :param other: Value to intersect with
        :return: Updated rectangle
        """
        # The single-argument instance ``Intersect(Rectangle)`` overload mutates in place and
        # returns void; use the static ``Rectangle.Intersect(a, b)`` overload, which returns the
        # intersection (an empty Rectangle when the two do not overlap).
        return Rectangle(
            raw_value=CSRectangle.Intersect(self.raw_value, other.raw_value)  # type: ignore
            if isinstance(other, Rectangle)
            else CSRectangle.Intersect(*[_.raw_value for _ in other])  # type: ignore
        )

    def intersects_with(self, other: Rectangle) -> bool:
        """Determines if this rectangle intersects with rect.

        :param other: Value to check
        :return: True if there is any intersection, otherwise False
        """
        return self.raw_value.IntersectsWith(other.raw_value)  # type: ignore

    def offset(self, x: Optional[int] = None, y: Optional[int] = None, point: Optional[Point] = None) -> None:
        """Adjusts the location of this rectangle by the specified amount.

        :param x: x-coordinate, defaults to None
        :param y: y-coordinate, defaults to None
        :param point: Point object, defaults to None
        """
        if point is None:
            self.raw_value.Offset(x, y)  # type: ignore
        else:
            self.raw_value.Offset(point.raw_value)  # type: ignore

    def to_string(self) -> str:
        """Converts the attributes of this Rectangle to a human-readable string.

        :return: Point as readable string.
        """
        return self.raw_value.ToString()  # type: ignore

    def union(self, others: Tuple[Rectangle, Rectangle]) -> Rectangle:
        """Gets a Rectangle structure that contains the union of two Rectangle structures.

        :param others: Tuple of rectangles to compare
        :return: A Rectangle structure that bounds the union of the two Rectangle structures.
        """
        return Rectangle(raw_value=self.raw_value.Union(*[_.raw_value for _ in others]))  # type: ignore

    def __eq__(self, other: object) -> bool:
        """Tests whether two Rectangle structures have equal location and size.

        Accepts any object (matches BaseModel signature) and returns False when the
        other object is not a Rectangle.
        """
        if not isinstance(other, Rectangle):
            return False

        return self.left == other.left and self.right == other.right

    def __ne__(self, other: object) -> bool:
        """Compares two Rectangle objects for inequality

        Accepts any object (matches BaseModel signature).
        """
        return not self == other

    def center(self) -> Point:
        """Returns center of this rectangle as a Point object

        :return: Point object
        """
        return Point(raw_value=(self.width / 2 + self.left, self.height / 2 + self.top))

    def north(self, by: int = 0) -> Point:
        """Returns North of the rectangle as a Point object

        :param by: Move by, defaults to 0
        :return: Point object
        """
        return Point(raw_value=(self.center().x, self.top + by))

    def east(self, by: int = 0) -> Point:
        """Returns East of the rectangle as a Point object

        :param by: Move by, defaults to 0
        :return: Point object
        """
        return Point(raw_value=(self.right + by, self.center().y))

    def south(self, by: int = 0) -> Point:
        """Returns South of the rectangle as a Point object

        :param by: Move by, defaults to 0
        :return: Point object
        """
        return Point(raw_value=(self.center().x, self.bottom + by))

    def west(self, by: int = 0) -> Point:
        """Returns West of the rectangle as a Point object

        :param by: Move by, defaults to 0
        :return: Point object
        """
        return Point(raw_value=(self.left + by, self.center().y))

    def immediate_exterior_north(self) -> Point:
        """Returns immediate exterior North

        :return: Point object
        """
        return self.north(-1)

    def immediate_interior_north(self) -> Point:
        """Returns immediate interior North

        :return: Point object
        """
        return self.north(1)

    def immediate_exterior_east(self) -> Point:
        """Returns immediate exterior East

        :return: Point object
        """
        return self.east(1)

    def immediate_interior_east(self) -> Point:
        """Returns immediate interior East

        :return: Point object
        """
        return self.east(-1)

    def immediate_exterior_south(self) -> Point:
        """Returns immediate exterior South

        :return: Point object
        """
        return self.south(1)

    def immediate_interior_south(self) -> Point:
        """Returns immediate interior South

        :return: Point object
        """
        return self.south(-1)

    def immediate_exterior_west(self) -> Point:
        """Returns immediate exterior West

        :return: Point object
        """
        return self.west(-1)

    def immediate_interior_west(self) -> Point:
        """Returns immediate interior West

        :return: Point object
        """
        return self.west(1)

    def make_even(self) -> Rectangle:
        """
        Makes the width and height of a rectangle a multiple of 2, if not already.

        This is a direct coversion of Even method listed in FlaUI.Core.Tools.ExtensionMethods class.

        :return: A new Rectangle object with even dimensions (optional), or None if the input rectangle is None.
        """
        # In-place modification (if possible)
        try:
            if self.width % 2 == 1:
                self.width -= 1
            if self.height % 2 == 1:
                self.height -= 1

        except AttributeError as exc:  # Handle cases where width/height are not modifiable
            raise ValueError("Something went wrong modifying width/height for the rectangle making it even.") from exc
        # Create a new self if in-place modification is not possible
        return Rectangle(raw_value=self.raw_value)
