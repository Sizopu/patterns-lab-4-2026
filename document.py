from __future__ import annotations

from typing import Any

from patterns.memento import DocumentMemento


class DrawingDocument:
    """Originator шаблона Memento: хранит фигуры и управляет своим снимком."""

    def __init__(self) -> None:
        self._shapes: list[Any] = []

    def add(self, shape: Any) -> None:
        self._shapes.append(shape)

    def remove(self, shape: Any) -> None:
        self._shapes.remove(shape)

    def shapes(self) -> tuple[Any, ...]:
        return tuple(self._shapes)

    def move_all(self, dx: float, dy: float) -> None:
        for shape in self._shapes:
            shape.move(dx, dy)

    def create_memento(self) -> DocumentMemento:
        """Сохранить текущее состояние в непрозрачный снимок."""
        return DocumentMemento(self._shapes)

    def restore(self, memento: DocumentMemento) -> None:
        """Восстановить документ из снимка, не раскрывая его содержимое."""
        if not isinstance(memento, DocumentMemento):
            raise TypeError("Ожидался снимок DocumentMemento")
        self._shapes = list(memento._restore_state())
