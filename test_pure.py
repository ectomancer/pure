from collections.abc import Callable
from typing import Any

from pure import ClassMethod, StaticMethod, π

class Contract:
  """By David Beazley."""
  #classmethod
  @ClassMethod
  def check(cls: Callable, value: Any) -> None:
    pass

class Typed(Contract):
  """By David Beazley."""
  type = None
  @ClassMethod
  def check(cls: Callable, value: Any) -> None:
    assert isinstance(value, cls.type), f'Expected {cls.type}.'

class Int(Typed):
  type = int

class String(Typed):
  type = str

class Float(Typed):
  type = float

class Complex(Typed):
  type = complex

class Shape:
  angle = 0
  angles = 0
  @StaticMethod
  def rad_deg(angle: float) -> float:
    return angle*180/π

class Square(Shape):
  angle = π/2  # Angle in radians.
  angles = 4

  @StaticMethod
  def area(side: float) -> float:
    return side*side

class Triangle(Shape):
  angle = π/3  # Angle in radians.
  angles = 3

  @StaticMethod
  def area(base: float, height: float) -> float:
    return 0.5*base*height

def test_classmethod():
    assert Int.check(1) is None
    assert Float.check(1.0) is None 
    assert Float.check(1e2) is None  # Only float.
    assert Float.check(4/4) is None  # / operator casts to float.
    assert String.check('ABC') is None
    assert String.check('') is None
    assert Complex.check(-6j) is None

def test_staticmethod():
    assert Square.area(5) == 25
    assert Square.angle*Square.angles == 2*π  # tau radians.
    assert Triangle.area(10, 5) == 25
    assert int(Triangle.rad_deg(Triangle.angle) + 0.5) == 60  # Degrees.

