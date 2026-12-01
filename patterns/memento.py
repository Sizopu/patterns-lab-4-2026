"""Реализация шаблона Memento для снимков документа."""

from __future__ import annotations

from copy import deepcopy
from typing import Iterable


class DocumentMemento:
    """Непрозрачный снимок состояния DrawingDocument.

    Снимок хранит глубокую копию набора фигур. Состояние закрыто внутри
    объекта: у клиента нет публичного метода для чтения или изменения данных.
    DrawingDocument использует внутренний метод _restore_state() при
    восстановлении. Глубокое копирование не позволяет последующим изменениям
    фигур повлиять на уже сохранённый снимок.
    """

    __slots__ = ("__state",)

    def __init__(self, shapes: Iterable[object]) -> None:
        self.__state = deepcopy(tuple(shapes))

    def _restore_state(self) -> tuple[object, ...]:
        """Вернуть новую копию состояния только для Originator."""
        return deepcopy(self.__state)
