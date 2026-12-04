
# geometric_lib

## 1. Описание проекта

**geometric_lib** — библиотека на Python для вычисления площадей
и периметров геометрических фигур.

Проект состоит из четырёх модулей:

| Модуль | Назначение |
|---|---|
| `circle.py` | Вычисления для круга |
| `square.py` | Вычисления для квадрата |
| `rectangle.py` | Вычисления для прямоугольника |
| `triangle.py` | Вычисления для треугольника |

## 2. Справочник функций

Все функции принимают числовые параметры и возвращают
результат вычисления.

| Модуль | Функция | Параметры | Формула | Пример и результат |
|---|---|---|---|---|
| circle | `area(r)` | `r` | S = πr² | `round(circle.area(2), 2)` → 12.57 |
| circle | `perimeter(r)` | `r` | P = 2πr | `round(circle.perimeter(2), 2)` → 12.57 |
| square | `area(a)` | `a` | S = a² | `square.area(3)` → 9 |
| square | `perimeter(a)` | `a` | P = 4a | `square.perimeter(3)` → 12 |
| rectangle | `area(a, b)` | `a`, `b` | S = ab | `rectangle.area(3, 4)` → 12 |
| rectangle | `perimeter(a, b)` | `a`, `b` | P = 2(a+b) | `rectangle.perimeter(3, 4)` → 14 |
| triangle | `area(a, h)` | `a`, `h` | S = ah/2 | `triangle.area(6, 4)` → 12.0 |
| triangle | `perimeter(a, b, c)` | `a`, `b`, `c` | P = a+b+c | `triangle.perimeter(3, 4, 5)` → 12 |

## 3. Описание параметров

| Модуль | Параметр | Описание |
|---|---|---|
| circle | `r` | Радиус круга |
| square | `a` | Сторона квадрата |
| rectangle | `a` | Первая сторона прямоугольника |
| rectangle | `b` | Вторая сторона прямоугольника |
| triangle.area | `a` | Основание треугольника |
| triangle.area | `h` | Высота треугольника к основанию `a` |
| triangle.perimeter | `a` | Первая сторона треугольника |
| triangle.perimeter | `b` | Вторая сторона треугольника |
| triangle.perimeter | `c` | Третья сторона треугольника |

## 4. Пример использования

Для использования функций необходимо импортировать
соответствующие модули.

```python
import circle
import square
import rectangle
import triangle

print(round(circle.area(2), 2))
print(square.area(3))
print(rectangle.perimeter(3, 4))
print(triangle.area(6, 4))
```

Результат выполнения:

```text
12.57
9
14
12.0
```

## 5. История изменений

История разработки проекта без последнего коммита,
сохраняющего текущую версию документации.

| Хеш коммита | Описание изменений |
|---|---|
| `e50a973` | docs: add documentation for lab 2 |
| `100fa47` | была исправлена ошибка |
| `246073f` | добавил новый файл |
| `d078c8d` | L-03: Docs added |
| `8ba9aeb` | L-03: Circle and square added |
