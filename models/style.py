from dataclasses import dataclass


@dataclass
class Style:
    """Изменяемый стиль фигуры.

    В отличие от исходного состояния, копирование фигур теперь выполняется
    глубоко, поэтому копия получает собственный объект Style.
    """

    stroke: str = "black"
    fill: str = "transparent"
    stroke_width: float = 1.0
    font_family: str = "sans-serif"
