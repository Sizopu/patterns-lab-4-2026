from models import Circle, Point, Prototype, Rectangle, Style, TextLabel


def test_circle_clone_is_independent_including_style() -> None:
    original = Circle(Point(2, 3), 7, Style(stroke="blue", fill="yellow"))

    clone = original.clone()

    assert isinstance(original, Prototype)
    assert clone == original
    assert clone is not original
    assert clone.style is not original.style

    clone.move(10, -2)
    clone.style.fill = "red"

    assert original.center == Point(2, 3)
    assert original.style.fill == "yellow"
    assert clone.center == Point(12, 1)
    assert clone.style.fill == "red"


def test_rectangle_clone_preserves_geometry_and_separates_style() -> None:
    original = Rectangle(Point(4, 5), 20, 8, Style(fill="green"))

    clone = original.clone()
    clone.style.stroke = "purple"

    assert clone == Rectangle(Point(4, 5), 20, 8, Style(fill="green", stroke="purple"))
    assert original.style.stroke == "black"


def test_text_label_clone_is_independent() -> None:
    original = TextLabel(Point(1, 2), "Hello", Style(font_family="serif"))

    clone = original.clone()
    clone.move(5, 5)
    clone.text = "Copied"
    clone.style.font_family = "monospace"

    assert original.position == Point(1, 2)
    assert original.text == "Hello"
    assert original.style.font_family == "serif"


def test_clone_can_be_added_to_document_without_aliasing_source() -> None:
    from document import DrawingDocument

    document = DrawingDocument()
    original = Circle(Point(0, 0), 3, Style(fill="blue"))
    document.add(original)

    duplicate = original.clone()
    duplicate.move(10, 0)
    document.add(duplicate)

    assert len(document.shapes()) == 2
    assert document.shapes()[0].center == Point(0, 0)
    assert document.shapes()[1].center == Point(10, 0)
    assert document.shapes()[0].style is not document.shapes()[1].style
