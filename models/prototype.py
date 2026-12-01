"""Контракт шаблона Prototype для объектов редактора."""

from __future__ import annotations

from typing import Protocol, Self, runtime_checkable


@runtime_checkable
class Prototype(Protocol):
    """Объект, который умеет создавать независимую копию самого себя.

    Протокол задаёт общий интерфейс, не заставляя фигуры наследоваться
    от конкретного базового класса. Это сохраняет простоту исходных моделей.
    """

    def clone(self) -> Self:
        """Вернуть независимую копию объекта."""
        ...
