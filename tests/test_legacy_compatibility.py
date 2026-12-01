from document import DrawingDocument
from legacy import export_to_dict, render_text
from models import Circle, Point, Rectangle, Style, TextLabel


def test_legacy_text_rendering_still_works() -> None:
    document = DrawingDocument()
    document.add(Circle(Point(10, 10), 5, Style(fill="lightblue")))
    document.add(Rectangle(Point(20, 15), 30, 10, Style(fill="lightblue")))
    document.add(TextLabel(Point(5, 40), "Design Patterns", Style(font_family="serif")))

    assert render_text(document.shapes()).splitlines() == [
        "Circle(center=(10, 10), radius=5, fill=lightblue)",
        "Rectangle(top_left=(20, 15), size=30x10, fill=lightblue)",
        "Text(position=(5, 40), text='Design Patterns', font=serif)",
    ]


def test_legacy_dictionary_export_still_works() -> None:
    document = DrawingDocument()
    document.add(Circle(Point(1, 2), 3))
    document.add(Rectangle(Point(4, 5), 6, 7))
    document.add(TextLabel(Point(8, 9), "test"))

    assert export_to_dict(document.shapes()) == [
        {"type": "circle", "x": 1, "y": 2, "radius": 3},
        {"type": "rectangle", "x": 4, "y": 5, "width": 6, "height": 7},
        {"type": "text", "x": 8, "y": 9, "text": "test"},
    ]


def test_legacy_functions_reject_unknown_shape() -> None:
    class UnknownShape:
        pass

    try:
        render_text((UnknownShape(),))
    except TypeError as error:
        assert "Unsupported shape" in str(error)
    else:
        raise AssertionError("render_text должен отклонять неизвестный тип")

    try:
        export_to_dict((UnknownShape(),))
    except TypeError as error:
        assert "Unsupported shape" in str(error)
    else:
        raise AssertionError("export_to_dict должен отклонять неизвестный тип")
