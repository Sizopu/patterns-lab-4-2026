"""Демонстрация совместной работы Prototype и Memento."""

from document import DrawingDocument
from legacy import export_to_dict, render_text
from models import Circle, Point, Rectangle, Style, TextLabel
from patterns import DocumentHistory


def build_demo_document() -> DrawingDocument:
    document = DrawingDocument()
    shared_look_1 = Style(stroke="navy", fill="lightblue", stroke_width=2)
    shared_look_2 = Style(stroke="navy", fill="lightblue", stroke_width=2)

    document.add(Circle(Point(10, 10), 5, shared_look_1))
    document.add(Rectangle(Point(20, 15), 30, 10, shared_look_2))
    document.add(TextLabel(Point(5, 40), "Design Patterns", Style(font_family="serif")))
    return document


def main() -> None:
    document = build_demo_document()
    history = DocumentHistory(document)

    print("=== Исходный документ ===")
    print(render_text(document.shapes()))

    # Prototype: фигура создаёт независимую глубокую копию самой себя.
    original_circle = document.shapes()[0]
    circle_copy = original_circle.clone()
    circle_copy.move(15, 0)
    circle_copy.style.fill = "orange"

    # Memento: добавление копии выполняется через историю документа.
    history.execute(lambda: document.add(circle_copy))
    print("\n=== После копирования окружности (Prototype + Memento) ===")
    print(render_text(document.shapes()))

    # Отмена и повтор именно добавления клона наглядно связывают оба шаблона.
    history.undo()
    print("\n=== После undo добавления копии ===")
    print(render_text(document.shapes()))

    history.redo()
    print("\n=== После redo добавления копии ===")
    print(render_text(document.shapes()))

    # Ещё одно изменение документа, которое также можно отменить и повторить.
    history.execute(lambda: document.move_all(5, 3))
    print("\n=== После перемещения всех фигур ===")
    print(render_text(document.shapes()))

    history.undo()
    print("\n=== После undo ===")
    print(render_text(document.shapes()))

    history.redo()
    print("\n=== После redo ===")
    print(render_text(document.shapes()))

    print("\n=== Экспорт документа ===")
    print(export_to_dict(document.shapes()))


if __name__ == "__main__":
    main()
