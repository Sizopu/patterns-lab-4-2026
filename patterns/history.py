"""Caretaker для истории состояний документа (undo/redo)."""

from __future__ import annotations

from typing import Callable, TypeVar, TYPE_CHECKING

from .memento import DocumentMemento

if TYPE_CHECKING:
    from document import DrawingDocument

T = TypeVar("T")


class DocumentHistory:
    """Управляет снимками, не анализируя внутреннее устройство документа.

    Изменения выполняются через execute(). Перед операцией сохраняется
    Memento. В случае исключения документ возвращается к исходному состоянию.
    """

    def __init__(self, document: DrawingDocument, max_history: int = 100) -> None:
        if max_history < 1:
            raise ValueError("max_history должен быть не меньше 1")
        self._document = document
        self._max_history = max_history
        self._undo_stack: list[DocumentMemento] = []
        self._redo_stack: list[DocumentMemento] = []

    @property
    def can_undo(self) -> bool:
        return bool(self._undo_stack)

    @property
    def can_redo(self) -> bool:
        return bool(self._redo_stack)

    def execute(self, action: Callable[[], T]) -> T:
        """Выполнить действие и сохранить возможность его отмены.

        Перед вызовом действия создаётся снимок. Если действие завершилось
        ошибкой, снимок восстанавливается, а исключение передаётся вызывающему
        коду. После успешного нового действия история redo очищается.
        """
        before = self._document.create_memento()
        try:
            result = action()
        except Exception:
            self._document.restore(before)
            raise

        self._undo_stack.append(before)
        if len(self._undo_stack) > self._max_history:
            self._undo_stack.pop(0)
        self._redo_stack.clear()
        return result

    def undo(self) -> bool:
        """Отменить последнее действие. Вернуть False, если отменять нечего."""
        if not self._undo_stack:
            return False

        current = self._document.create_memento()
        previous = self._undo_stack.pop()
        self._redo_stack.append(current)
        self._document.restore(previous)
        return True

    def redo(self) -> bool:
        """Повторить отменённое действие. Вернуть False, если нечего повторять."""
        if not self._redo_stack:
            return False

        current = self._document.create_memento()
        next_state = self._redo_stack.pop()
        self._undo_stack.append(current)
        if len(self._undo_stack) > self._max_history:
            self._undo_stack.pop(0)
        self._document.restore(next_state)
        return True

    def clear(self) -> None:
        """Удалить всю историю, не изменяя сам документ."""
        self._undo_stack.clear()
        self._redo_stack.clear()
