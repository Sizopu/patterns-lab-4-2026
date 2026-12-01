from copy import deepcopy
from dataclasses import dataclass, field
from typing import Self

from .geometry import Point
from .style import Style


@dataclass
class Circle:
    center: Point
    radius: float
    style: Style = field(default_factory=Style)

    def move(self, dx: float, dy: float) -> None:
        self.center = Point(self.center.x + dx, self.center.y + dy)

    def clone(self) -> Self:
        """Создать глубокую копию окружности (Prototype)."""
        return deepcopy(self)


@dataclass
class Rectangle:
    top_left: Point
    width: float
    height: float
    style: Style = field(default_factory=Style)

    def move(self, dx: float, dy: float) -> None:
        self.top_left = Point(self.top_left.x + dx, self.top_left.y + dy)

    def clone(self) -> Self:
        """Создать глубокую копию прямоугольника (Prototype)."""
        return deepcopy(self)


@dataclass
class TextLabel:
    position: Point
    text: str
    style: Style = field(default_factory=Style)

    def move(self, dx: float, dy: float) -> None:
        self.position = Point(self.position.x + dx, self.position.y + dy)

    def clone(self) -> Self:
        """Создать глубокую копию текстовой метки (Prototype)."""
        return deepcopy(self)
