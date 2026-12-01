import pytest

from document import DrawingDocument
from models import Circle, Point, Rectangle, Style, TextLabel
from patterns import DocumentHistory, DocumentMemento


def make_document() -> DrawingDocument:
    document = DrawingDocument()
    document.add(Circle(Point(1, 2), 3, Style(fill="blue")))
    document.add(Rectangle(Point(4, 5), 6, 7, Style(fill="green")))
    document.add(TextLabel(Point(8, 9), "snapshot", Style(font_family="serif")))
    return document


def test_memento_restores_full_document_state() -> None:
    document = make_document()
    snapshot = document.create_memento()

    document.move_all(100, 200)
    document.shapes()[0].style.fill = "red"
    document.add(Circle(Point(0, 0), 1))

    document.restore(snapshot)

    shapes = document.shapes()
    assert len(shapes) == 3
    assert shapes[0].center == Point(1, 2)
    assert shapes[0].style.fill == "blue"
    assert shapes[1].top_left == Point(4, 5)
    assert shapes[2].position == Point(8, 9)
    assert shapes[2].text == "snapshot"


def test_memento_is_not_affected_by_changes_to_original_objects() -> None:
    document = make_document()
    snapshot = document.create_memento()

    document.shapes()[0].style.fill = "changed"
    document.shapes()[0].move(50, 50)
    document.restore(snapshot)

    restored_circle = document.shapes()[0]
    assert restored_circle.center == Point(1, 2)
    assert restored_circle.style.fill == "blue"


def test_restore_rejects_wrong_object() -> None:
    document = make_document()

    with pytest.raises(TypeError, match="DocumentMemento"):
        document.restore(object())  # type: ignore[arg-type]


def test_history_undo_and_redo_move() -> None:
    document = make_document()
    history = DocumentHistory(document)

    history.execute(lambda: document.move_all(10, -5))
    assert document.shapes()[0].center == Point(11, -3)
    assert history.can_undo
    assert not history.can_redo

    assert history.undo() is True
    assert document.shapes()[0].center == Point(1, 2)
    assert history.can_redo

    assert history.redo() is True
    assert document.shapes()[0].center == Point(11, -3)
    assert not history.can_redo


def test_history_undo_and_redo_add_and_remove() -> None:
    document = make_document()
    history = DocumentHistory(document)
    circle = Circle(Point(30, 40), 5)

    history.execute(lambda: document.add(circle))
    assert len(document.shapes()) == 4

    assert history.undo()
    assert len(document.shapes()) == 3

    assert history.redo()
    assert len(document.shapes()) == 4
    assert document.shapes()[-1].center == Point(30, 40)

    history.execute(lambda: document.remove(document.shapes()[-1]))
    assert len(document.shapes()) == 3
    assert history.undo()
    assert len(document.shapes()) == 4


def test_new_action_after_undo_clears_redo_stack() -> None:
    document = make_document()
    history = DocumentHistory(document)

    history.execute(lambda: document.move_all(1, 1))
    assert history.undo()
    assert history.can_redo

    history.execute(lambda: document.move_all(2, 2))
    assert not history.can_redo
    assert document.shapes()[0].center == Point(3, 4)


def test_failed_action_rolls_back_document_and_does_not_add_history() -> None:
    document = make_document()
    history = DocumentHistory(document)

    def broken_action() -> None:
        document.move_all(100, 100)
        document.add(Circle(Point(999, 999), 1))
        raise RuntimeError("simulated failure")

    with pytest.raises(RuntimeError, match="simulated failure"):
        history.execute(broken_action)

    assert len(document.shapes()) == 3
    assert document.shapes()[0].center == Point(1, 2)
    assert not history.can_undo
    assert not history.can_redo


def test_history_respects_maximum_size() -> None:
    document = make_document()
    history = DocumentHistory(document, max_history=2)

    history.execute(lambda: document.move_all(1, 0))
    history.execute(lambda: document.move_all(1, 0))
    history.execute(lambda: document.move_all(1, 0))

    assert history.undo()
    assert document.shapes()[0].center == Point(3, 2)
    assert history.undo()
    assert document.shapes()[0].center == Point(2, 2)
    assert not history.undo()


def test_history_validates_maximum_size_and_can_be_cleared() -> None:
    document = make_document()
    with pytest.raises(ValueError):
        DocumentHistory(document, max_history=0)

    history = DocumentHistory(document)
    history.execute(lambda: document.move_all(1, 1))
    history.clear()
    assert not history.can_undo
    assert not history.can_redo
    assert document.shapes()[0].center == Point(2, 3)


def test_history_returns_action_result() -> None:
    document = make_document()
    history = DocumentHistory(document)

    result = history.execute(lambda: "done")

    assert result == "done"
    assert history.can_undo


def test_memento_type_is_explicit() -> None:
    document = make_document()
    assert isinstance(document.create_memento(), DocumentMemento)
