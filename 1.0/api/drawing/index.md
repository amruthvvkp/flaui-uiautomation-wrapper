# Drawing

## flaui.lib.system.drawing

This module provides a wrapper class for System.Drawing namespace objects. It also defines an Enum class KnownColor that specifies the known system colors. Wrapper class for System.Drawing namespace objects

### Color

Represents an ARGB (alpha, red, green, blue) color from System.Drawing.Color object

#### from\_argb

```
from_argb(
    argb: Optional[int] = None,
    alpha: Optional[int] = None,
    base_color: Optional[ColorData] = None,
    red: Optional[int] = None,
    green: Optional[int] = None,
    blue: Optional[int] = None,
) -> ColorData
```

Creates a ColorData object from various input formats matching C\# System.Drawing.Color

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `argb` | `Optional[int]` | A value specifying the 32-bit ARGB value, defaults to None | `None` |
| `alpha` | `Optional[int]` | The alpha component. Valid values are 0 through 255, defaults to None | `None` |
| `base_color` | `Optional[ColorData]` | The System.Drawing.Color from which to create the new System.Drawing.Color, defaults to None | `None` |
| `red` | `Optional[int]` | The red component. Valid values are 0 through 255, defaults to None | `None` |
| `green` | `Optional[int]` | The green component. Valid values are 0 through 255, defaults to None | `None` |
| `blue` | `Optional[int]` | The blue component. Valid values are 0 through 255, defaults to None | `None` |

Returns:

| Type | Description |
| --- | --- |
| `ColorData` | The ColorData object representing the color. |

Raises:

| Type | Description |
| --- | --- |
| `ValueError` | On invalid input combination |

#### from\_known\_color

```
from_known_color(known_color: KnownColor) -> ColorData
```

Creates a System.Drawing.Color structure from the specified predefined color.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `known_color` | `KnownColor` | An element of the System.Drawing.KnownColor enumeration. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `ColorData` | The System.Drawing.Color that this method creates. |

#### from\_name

```
from_name(name: str) -> ColorData
```

Creates a System.Drawing.Color structure from the specified name of a predefined color.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `name` | `str` | A string that is the name of a predefined color. Valid names are the same as the names of the elements of the System.Drawing.KnownColor enumeration. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `ColorData` | The System.Drawing.Color that this method creates. |

### ColorData

Bases: `BaseModel`

Represents an ARGB (alpha, red, green, blue) System.Drawing.Color color object.

#### a

```
a: int
```

Gets the alpha component value of this System.Drawing.Color structure.

Returns:

| Type | Description |
| --- | --- |
| `int` | The alpha component value of this System.Drawing.Color. |

#### b

```
b: int
```

Gets the blue component value of this System.Drawing.Color structure.

Returns:

| Type | Description |
| --- | --- |
| `int` | The blue component value of this System.Drawing.Color. |

#### g

```
g: int
```

Gets the green component value of this System.Drawing.Color structure.

Returns:

| Type | Description |
| --- | --- |
| `int` | The green component value of this System.Drawing.Color. |

#### is\_empty

```
is_empty: bool
```

Specifies whether this System.Drawing.Color structure is uninitialized.

Returns:

| Type | Description |
| --- | --- |
| `bool` | This property returns True if this color is uninitialized; otherwise, False. |

#### is\_known\_color

```
is_known_color: bool
```

Gets a value indicating whether this System.Drawing.Color structure is a predefined color. Predefined colors are represented by the elements of the System.Drawing.KnownColor enumeration.

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if this System.Drawing.Color was created from a predefined color by using either the System.Drawing.Color.FromName(System.String) method or the System.Drawing.Color.FromKnownColor(System.Drawing.KnownColor) method; otherwise, False. |

#### is\_named\_color

```
is_named_color: bool
```

Gets a value indicating whether this System.Drawing.Color structure is a named color or a member of the System.Drawing.KnownColor enumeration.

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if this System.Drawing.Color was created by using either the System.Drawing.Color.FromName(System.String) method or the System.Drawing.Color.FromKnownColor(System.Drawing.KnownColor) method; otherwise, False. |

#### is\_system\_color

```
is_system_color: str
```

Gets a value indicating whether this System.Drawing.Color structure is a system color. A system color is a color that is used in a Windows display element. System colors are represented by elements of the System.Drawing.KnownColor enumeration.

Returns:

| Type | Description |
| --- | --- |
| `str` | True if this System.Drawing.Color was created from a system color by using either the System.Drawing.Color.FromName(System.String) method or the System.Drawing.Color.FromKnownColor(System.Drawing.KnownColor) method; otherwise, False. |

#### name

```
name: str
```

Gets the name of this System.Drawing.Color.

Returns:

| Type | Description |
| --- | --- |
| `str` | The name of this System.Drawing.Color. |

#### r

```
r: int
```

Gets the red component value of this System.Drawing.Color structure.

Returns:

| Type | Description |
| --- | --- |
| `int` | The red component value of this System.Drawing.Color. |

#### equals

```
equals(another_color: ColorData) -> bool
```

Indicates whether the current object is equal to another object of the same type.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `another_color` | `ColorData` | An object to compare with this object. | *required* |

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if the current object is equal to other; otherwise, False. |

#### get\_brightness

```
get_brightness() -> float
```

Gets the hue-saturation-lightness (HSL) lightness value for this System.Drawing.Color structure.

Returns:

| Type | Description |
| --- | --- |
| `float` | The lightness of this System.Drawing.Color. The lightness ranges from 0.0 through 1.0, where 0.0 represents black and 1.0 represents white. |

#### get\_hash\_code

```
get_hash_code() -> int
```

Returns a hash code for this System.Drawing.Color structure.

Returns:

| Type | Description |
| --- | --- |
| `int` | An integer value that specifies the hash code for this System.Drawing.Color. |

#### get\_hue

```
get_hue() -> float
```

Gets the hue-saturation-lightness (HSL) hue value, in degrees, for this System.Drawing.Color structure.

Returns:

| Type | Description |
| --- | --- |
| `float` | The hue, in degrees, of this System.Drawing.Color. The hue is measured in degrees, ranging from 0.0 through 360.0, in HSL color space. |

#### get\_saturation

```
get_saturation() -> float
```

Gets the hue-saturation-lightness (HSL) saturation value for this System.Drawing.Color structure.

Returns:

| Type | Description |
| --- | --- |
| `float` | The saturation of this System.Drawing.Color. The saturation ranges from 0.0 through 1.0, where 0.0 is grayscale and 1.0 is the most saturated. |

#### to\_argb

```
to_argb() -> int
```

Gets the 32-bit ARGB value of this System.Drawing.Color structure.

Returns:

| Type | Description |
| --- | --- |
| `int` | The 32-bit ARGB value of this System.Drawing.Color. |

#### to\_known\_color

```
to_known_color() -> KnownColor
```

Gets the System.Drawing.KnownColor value of this System.Drawing.Color structure.

Returns:

| Type | Description |
| --- | --- |
| `KnownColor` | An element of the System.Drawing.KnownColor enumeration, if the System.Drawing.Color is created from a predefined color by using either the System.Drawing.Color.FromName(System.String) method or the System.Drawing.Color.FromKnownColor(System.Drawing.KnownColor) method; otherwise, 0. |

#### to\_string

```
to_string() -> int
```

Converts this System.Drawing.Color structure to a human-readable string.

Returns:

| Type | Description |
| --- | --- |
| `int` | A string that is the name of this System.Drawing.Color, if the System.Drawing.Color is created from a predefined color by using either the System.Drawing.Color.FromName(System.String) method or the System.Drawing.Color.FromKnownColor(System.Drawing.KnownColor) method; otherwise, a string that consists of the ARGB component names and their values. |

### KnownColor

Bases: `Enum`

Specifies the known system colors

### Point

```
Point(
    x: Any = None,
    y: Optional[float] = None,
    *,
    raw_value: Any = None,
)
```

Bases: `BaseModel`

Represents a Point object, works with underlying C\# System.Drawing.Point object.

Note that this doesn't handle PointF object and the methods are currently listed only for Point object.

Create a point: `Point(10, 20)`.

A single positional value is converted instead: an `(x, y)` tuple, a C\# `Point`, a :class:`Size` or another :class:`Point`.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `x` | `Any` | The x-coordinate; floats are rounded. Needs `y`. | `None` |
| `y` | `Optional[float]` | The y-coordinate; floats are rounded. Needs `x`. | `None` |
| `raw_value` | `Any` | The value to convert, by keyword. Also accepts a packed `int`. | `None` |

Raises:

| Type | Description |
| --- | --- |
| `ValueError` | When only one coordinate is given, or coordinates are combined with `raw_value`. |

#### is\_empty

```
is_empty: bool
```

Indicates if the Point object is empty

Returns:

| Type | Description |
| --- | --- |
| `bool` | Flag True if empty else False |

#### x

```
x: int
```

Gets x-cordinate of this Point

Returns:

| Type | Description |
| --- | --- |
| `int` | x-cordinate of the Point |

#### y

```
y: int
```

Gets y-cordinate of this Point

Returns:

| Type | Description |
| --- | --- |
| `int` | y-cordinate of the Point |

#### \_\_add\_\_

```
__add__(other: Size) -> Point
```

Translates a point by a given Size

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `other` | `Size` | Size object to add | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Point` | A new Point object with the translated coordinates |

#### \_\_eq\_\_

```
__eq__(other: object) -> bool
```

Compares two Point objects for equality

Accepts any object (matches BaseModel signature) and returns False when the other object is not a Point.

#### \_\_ne\_\_

```
__ne__(other: object) -> bool
```

Compares two Point objects for inequality

Accepts any object (matches BaseModel signature).

#### \_\_repr\_\_

```
__repr__() -> str
```

Return the call that recreates this value.

#### \_\_sub\_\_

```
__sub__(other: Size) -> Point
```

Translates the Point by the negative of the specified Size.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `other` | `Size` | Size object to subtract | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Point` | A new Point object with the translated coordinates |

#### add

```
add(point: Point, size: Size) -> Point
```

Adds the specified Size tot he specified Point

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `point` | `Point` | The point to add | *required* |
| `size` | `Size` | The size to add | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Point` | The point that is the result of the addition operation |

#### distance

```
distance(
    other_x: Optional[int] = None,
    other_y: Optional[int] = None,
    other_point: Optional[Point] = None,
) -> float
```

Calculates the distance between two points or the distance between a point and an x/y coordinate pair.

This is similar to Distance method listed in FlaUI.Core.Tools.ExtensionMethods.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `other_x` | `Optional[int]` | The x-coordinate of the second point., defaults to None | `None` |
| `other_y` | `Optional[int]` | The y-coordinate of the second point., defaults to None | `None` |
| `other_point` | `Optional[Point]` | The second point, defaults to None | `None` |

Returns:

| Type | Description |
| --- | --- |
| `float` | Distance calculated |

#### equals

```
equals(other: Point) -> bool
```

Specifies whether this point instance contains the same coordinates as another point.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `other` | `Point` | Value to compare | *required* |

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if equal, else False |

#### get\_hash\_code

```
get_hash_code() -> int
```

Returns a hash code for this Point.

Returns:

| Type | Description |
| --- | --- |
| `int` | An integer value that specifies the hash code for this Point. |

#### offset

```
offset(
    x: Optional[int] = None,
    y: Optional[int] = None,
    point: Optional[Point] = None,
) -> None
```

Translates this Point by the specified amount/specified Point

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `x` | `Optional[int]` | x-coordinate, defaults to None | `None` |
| `y` | `Optional[int]` | y-coordinate, defaults to None | `None` |
| `point` | `Optional[Point]` | Point object, defaults to None | `None` |

#### parse\_cs\_object

```
parse_cs_object(
    v: Union[
        int,
        Tuple[int, int],
        Tuple[float, float],
        Point,
        Size,
    ],
) -> Point
```

Parses C\# Point object from System.Drawing namespace

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `v` | `Union[int, Tuple[int, int], Tuple[float, float], Point, Size]` | Input value | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Point` | Parsed C\# object |

#### subtract

```
subtract(point: Point, size: Size) -> Point
```

Returns the result of subtracting specified Size from the specified Point.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `point` | `Point` | Point object | *required* |
| `size` | `Size` | Size object | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Point` | Subtracted Point object |

#### to\_size

```
to_size() -> Size
```

Explicitly converts the specified Point structure to Size structure

Returns:

| Type | Description |
| --- | --- |
| `Size` | Size object |

#### to\_string

```
to_string() -> str
```

Converts this Point to a human-readable string.

Returns:

| Type | Description |
| --- | --- |
| `str` | Point as readable string. |

### Rectangle

```
Rectangle(
    x: Any = None,
    y: Any = None,
    width: Optional[float] = None,
    height: Optional[float] = None,
    *,
    raw_value: Any = None,
)
```

Bases: `BaseModel`

Represents a Rectangle object, works with underlying C\# System.Drawing.Rectangle object.

Note that this doesn't handle RectangleF object and the methods are currently listed only for Rectangle object.

Create a rectangle: `Rectangle(10, 20, 30, 40)` or `Rectangle(Point(10, 20), Size(30, 40))`.

A single positional value is converted instead: an `[x, y, width, height]` list, a C\# `Rectangle` or another :class:`Rectangle`.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `x` | `Any` | The left edge; floats are rounded. Needs `y`, `width` and `height`. | `None` |
| `y` | `Any` | The top edge; floats are rounded. | `None` |
| `width` | `Optional[float]` | The width; floats are rounded. | `None` |
| `height` | `Optional[float]` | The height; floats are rounded. | `None` |
| `raw_value` | `Any` | The value to convert, by keyword. | `None` |

Raises:

| Type | Description |
| --- | --- |
| `ValueError` | When only some parts are given, or parts are combined with `raw_value`. |

#### bottom

```
bottom: int
```

Gets the y-coordinate that is the sum of the Y and Height property values of this Rectangle structure.

Returns:

| Type | Description |
| --- | --- |
| `int` | Parsed value |

#### height

```
height: int
```

Gets vertical component of this Size

Returns:

| Type | Description |
| --- | --- |
| `int` | Vertical component of the Size |

#### is\_empty

```
is_empty: bool
```

Indicates if the Point object is empty

Returns:

| Type | Description |
| --- | --- |
| `bool` | Flag True if empty else False |

#### left

```
left: int
```

Gets the x-coordinate of the left edge of this Rectangle structure.

Returns:

| Type | Description |
| --- | --- |
| `int` | X-coordinate |

#### location

```
location: Point
```

Gets or sets the coordinates of the upper-left corner of this Rectangle structure.

Returns:

| Type | Description |
| --- | --- |
| `Point` | Point object |

#### right

```
right: int
```

Gets the x-coordinate that is the sum of X and Width property values of this Rectangle structure.

Returns:

| Type | Description |
| --- | --- |
| `int` | X-coordinate |

#### size

```
size: Size
```

Gets the size of this Rectangle.

Returns:

| Type | Description |
| --- | --- |
| `Size` | Size objects |

#### top

```
top: int
```

Gets the y-coordinate of the top edge of this Rectangle structure.

Returns:

| Type | Description |
| --- | --- |
| `int` | Y-coordinate |

#### width

```
width: int
```

Gets the width of this Rectangle structure.

Returns:

| Type | Description |
| --- | --- |
| `int` | Width value |

#### x

```
x: int
```

Gets the x of this Rectangle structure.

Returns:

| Type | Description |
| --- | --- |
| `int` | X value |

#### y

```
y: int
```

Gets the y of this Rectangle structure.

Returns:

| Type | Description |
| --- | --- |
| `int` | Y value |

#### \_\_eq\_\_

```
__eq__(other: object) -> bool
```

Tests whether two Rectangle structures have equal location and size.

Accepts any object (matches BaseModel signature) and returns False when the other object is not a Rectangle.

#### \_\_ne\_\_

```
__ne__(other: object) -> bool
```

Compares two Rectangle objects for inequality

Accepts any object (matches BaseModel signature).

#### \_\_repr\_\_

```
__repr__() -> str
```

Return the call that recreates this value.

#### center

```
center() -> Point
```

Returns center of this rectangle as a Point object

Returns:

| Type | Description |
| --- | --- |
| `Point` | Point object |

#### contains

```
contains(other: Union[Tuple[int, int], Point]) -> bool
```

Determines if the specified point is contained within this Rectangle structure.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `other` | `Union[Tuple[int, int], Point]` | Value to compare | *required* |

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if it contains, else False |

#### east

```
east(by: int = 0) -> Point
```

Returns East of the rectangle as a Point object

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `by` | `int` | Move by, defaults to 0 | `0` |

Returns:

| Type | Description |
| --- | --- |
| `Point` | Point object |

#### equals

```
equals(other: Rectangle) -> bool
```

Specifies whether this Rectangle instance contains the same coordinates as another point.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `other` | `Rectangle` | Value to compare | *required* |

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if equal, else False |

#### from\_ltrb

```
from_ltrb(value: List[int]) -> Rectangle
```

Creates a Rectangle structure with the specified edge locations.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `List[int]` | Value to set | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Rectangle` | Rectangle object |

#### get\_hash\_code

```
get_hash_code() -> int
```

Returns a hash code for this Rectangle.

Returns:

| Type | Description |
| --- | --- |
| `int` | An integer value that specifies the hash code for this Rectangle. |

#### immediate\_exterior\_east

```
immediate_exterior_east() -> Point
```

Returns immediate exterior East

Returns:

| Type | Description |
| --- | --- |
| `Point` | Point object |

#### immediate\_exterior\_north

```
immediate_exterior_north() -> Point
```

Returns immediate exterior North

Returns:

| Type | Description |
| --- | --- |
| `Point` | Point object |

#### immediate\_exterior\_south

```
immediate_exterior_south() -> Point
```

Returns immediate exterior South

Returns:

| Type | Description |
| --- | --- |
| `Point` | Point object |

#### immediate\_exterior\_west

```
immediate_exterior_west() -> Point
```

Returns immediate exterior West

Returns:

| Type | Description |
| --- | --- |
| `Point` | Point object |

#### immediate\_interior\_east

```
immediate_interior_east() -> Point
```

Returns immediate interior East

Returns:

| Type | Description |
| --- | --- |
| `Point` | Point object |

#### immediate\_interior\_north

```
immediate_interior_north() -> Point
```

Returns immediate interior North

Returns:

| Type | Description |
| --- | --- |
| `Point` | Point object |

#### immediate\_interior\_south

```
immediate_interior_south() -> Point
```

Returns immediate interior South

Returns:

| Type | Description |
| --- | --- |
| `Point` | Point object |

#### immediate\_interior\_west

```
immediate_interior_west() -> Point
```

Returns immediate interior West

Returns:

| Type | Description |
| --- | --- |
| `Point` | Point object |

#### inflate

```
inflate(value: Tuple[int, int]) -> Rectangle
```

Enlarges this Rectangle by the specified amount.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `Tuple[int, int]` | Value to enlarge | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Rectangle` | Enlarged Rectangle |

#### intersect

```
intersect(
    other: Union[Rectangle, Tuple[Rectangle, Rectangle]],
) -> Rectangle
```

Replaces this Rectangle with the intersection of itself and the specified Rectangle. Returns a third Rectangle structure that represents the intersection of two other Rectangle structures. If there is no intersection, an empty Rectangle is returned.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `other` | `Union[Rectangle, Tuple[Rectangle, Rectangle]]` | Value to intersect with | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Rectangle` | Updated rectangle |

#### intersects\_with

```
intersects_with(other: Rectangle) -> bool
```

Determines if this rectangle intersects with rect.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `other` | `Rectangle` | Value to check | *required* |

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if there is any intersection, otherwise False |

#### make\_even

```
make_even() -> Rectangle
```

Makes the width and height of a rectangle a multiple of 2, if not already.

This is a direct coversion of Even method listed in FlaUI.Core.Tools.ExtensionMethods class.

Returns:

| Type | Description |
| --- | --- |
| `Rectangle` | A new Rectangle object with even dimensions (optional), or None if the input rectangle is None. |

#### north

```
north(by: int = 0) -> Point
```

Returns North of the rectangle as a Point object

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `by` | `int` | Move by, defaults to 0 | `0` |

Returns:

| Type | Description |
| --- | --- |
| `Point` | Point object |

#### offset

```
offset(
    x: Optional[int] = None,
    y: Optional[int] = None,
    point: Optional[Point] = None,
) -> None
```

Adjusts the location of this rectangle by the specified amount.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `x` | `Optional[int]` | x-coordinate, defaults to None | `None` |
| `y` | `Optional[int]` | y-coordinate, defaults to None | `None` |
| `point` | `Optional[Point]` | Point object, defaults to None | `None` |

#### parse\_cs\_object

```
parse_cs_object(
    v: Union[List[int], Tuple[Point, Size], Rectangle],
) -> Point
```

Parses C\# Rectangle object from System.Drawing namespace

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `v` | `Union[List[int], Tuple[Point, Size], Rectangle]` | Input value | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Point` | Parsed C\# object |

#### south

```
south(by: int = 0) -> Point
```

Returns South of the rectangle as a Point object

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `by` | `int` | Move by, defaults to 0 | `0` |

Returns:

| Type | Description |
| --- | --- |
| `Point` | Point object |

#### to\_string

```
to_string() -> str
```

Converts the attributes of this Rectangle to a human-readable string.

Returns:

| Type | Description |
| --- | --- |
| `str` | Point as readable string. |

#### union

```
union(others: Tuple[Rectangle, Rectangle]) -> Rectangle
```

Gets a Rectangle structure that contains the union of two Rectangle structures.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `others` | `Tuple[Rectangle, Rectangle]` | Tuple of rectangles to compare | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Rectangle` | A Rectangle structure that bounds the union of the two Rectangle structures. |

#### west

```
west(by: int = 0) -> Point
```

Returns West of the rectangle as a Point object

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `by` | `int` | Move by, defaults to 0 | `0` |

Returns:

| Type | Description |
| --- | --- |
| `Point` | Point object |

### Size

```
Size(
    width: Any = None,
    height: Optional[float] = None,
    *,
    raw_value: Any = None,
)
```

Bases: `BaseModel`

Represents a Size object, works with underlying C\# System.Drawing.Size object. Stores an ordered pair of integers, which specify a Height and Width.

Note, this does not utilize SizeF object, just works with Size object.

Create a size: `Size(30, 40)`.

A single positional value is converted instead: a `(width, height)` tuple, a C\# `Size`, a :class:`Point` or another :class:`Size`.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `width` | `Any` | The width; floats are rounded. Needs `height`. | `None` |
| `height` | `Optional[float]` | The height; floats are rounded. Needs `width`. | `None` |
| `raw_value` | `Any` | The value to convert, by keyword. | `None` |

Raises:

| Type | Description |
| --- | --- |
| `ValueError` | When only one part is given, or parts are combined with `raw_value`. |

#### height

```
height: int
```

Gets vertical component of this Size

Returns:

| Type | Description |
| --- | --- |
| `int` | Vertical component of the Size |

#### is\_empty

```
is_empty: bool
```

Indicates if the Size object is empty

Returns:

| Type | Description |
| --- | --- |
| `bool` | Flag True if empty else False |

#### width

```
width: int
```

Gets horizontal component of this Size

Returns:

| Type | Description |
| --- | --- |
| `int` | horizontal component of the Size |

#### \_\_add\_\_

```
__add__(other: Size) -> Size
```

Translates a size by a given Size

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `other` | `Size` | Size object to add | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Size` | A new Size object with the translated coordinates |

#### \_\_eq\_\_

```
__eq__(other: object) -> bool
```

Compares two Size objects for equality

Accepts any object (matches BaseModel signature) and returns False when the other object is not a Size.

#### \_\_ne\_\_

```
__ne__(other: object) -> bool
```

Compares two Size objects for inequality

Accepts any object (matches BaseModel signature).

#### \_\_repr\_\_

```
__repr__() -> str
```

Return the call that recreates this value.

#### \_\_sub\_\_

```
__sub__(other: Size) -> Size
```

Translates the Size by the negative of the specified Size.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `other` | `Size` | Size object to subtract | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Size` | A new Size object with the translated coordinates |

#### add

```
add(other: Size) -> Size
```

Adds the specified Size tot he specified Size

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `other` | `Size` | The size to add | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Size` | The size that is the result of the addition operation |

#### equals

```
equals(other: Size) -> bool
```

Specifies whether this size instance contains the same coordinates as another size.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `other` | `Size` | Value to compare | *required* |

Returns:

| Type | Description |
| --- | --- |
| `bool` | True if equal, else False |

#### get\_hash\_code

```
get_hash_code() -> int
```

Returns a hash code for this Size.

Returns:

| Type | Description |
| --- | --- |
| `int` | An integer value that specifies the hash code for this Size. |

#### parse\_cs\_object

```
parse_cs_object(
    v: Union[
        Tuple[int, int], Tuple[float, float], Point, Size
    ],
) -> Size
```

Parses C\# Size object from System.Drawing namespace

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `v` | `Union[Tuple[int, int], Tuple[float, float], Point, Size]` | Input value | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Size` | Parsed C\# object |

#### subtract

```
subtract(other: Size) -> Size
```

Returns the result of subtracting specified Size from the specified Size.

Parameters:

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `other` | `Size` | Size object | *required* |

Returns:

| Type | Description |
| --- | --- |
| `Size` | Subtracted Size object |

#### to\_point

```
to_point() -> Point
```

Explicitly converts Size structure to Point structure

Returns:

| Type | Description |
| --- | --- |
| `Point` | Parsed Point object |

#### to\_string

```
to_string() -> str
```

Converts this Size to a human-readable string.

Returns:

| Type | Description |
| --- | --- |
| `str` | Size as readable string. |
