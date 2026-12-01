# Структурная диаграмма решения

На диаграмме показаны два независимых шаблона и их совместное использование в демонстрационном сценарии.

```mermaid
classDiagram
    direction LR

    class Prototype {
        <<interface>>
        +clone() Self
    }
    class Circle {
        +center: Point
        +radius: float
        +style: Style
        +move(dx, dy)
        +clone() Circle
    }
    class Rectangle {
        +top_left: Point
        +width: float
        +height: float
        +style: Style
        +move(dx, dy)
        +clone() Rectangle
    }
    class TextLabel {
        +position: Point
        +text: str
        +style: Style
        +move(dx, dy)
        +clone() TextLabel
    }
    class DrawingDocument {
        -_shapes: list
        +add(shape)
        +remove(shape)
        +shapes() tuple
        +move_all(dx, dy)
        +create_memento() DocumentMemento
        +restore(memento)
    }
    class DocumentMemento {
        -__state: tuple
        +_restore_state() tuple
    }
    class DocumentHistory {
        -_document: DrawingDocument
        -_undo_stack: list
        -_redo_stack: list
        +execute(action)
        +undo() bool
        +redo() bool
        +clear()
        +can_undo bool
        +can_redo bool
    }
    class AppClient {
        +build_demo_document()
        +main()
    }

    Prototype <|.. Circle : реализует
    Prototype <|.. Rectangle : реализует
    Prototype <|.. TextLabel : реализует
    DrawingDocument --> DocumentMemento : создаёт / восстанавливает
    DocumentHistory o-- DocumentMemento : хранит снимки
    DocumentHistory --> DrawingDocument : управляет историей
    AppClient --> Prototype : вызывает clone()
    AppClient --> DocumentHistory : execute / undo / redo
    AppClient --> DrawingDocument : создаёт документ
```

## Пояснение связей

- `Circle`, `Rectangle` и `TextLabel` реализуют общий контракт `Prototype`. Каждая фигура сама создаёт свою глубокую копию.
- `DrawingDocument` — Originator шаблона Memento. Он знает текущее состояние и умеет создавать и восстанавливать снимки.
- `DocumentMemento` содержит закрытую копию состояния.
- `DocumentHistory` — Caretaker. Он владеет коллекциями снимков для отмены и повтора, но не анализирует поля фигур.
- `app.py` демонстрирует совместную работу: сначала клонирует фигуру, затем добавляет копию через историю документа и отменяет/повторяет это действие.
