import math

def area(r):
    """Вычисляет площадь круга по радиусу r.

    Пример: area(2) возвращает примерно 12.57.
    """
    return math.pi * r * r

def perimeter(r):
    """Вычисляет длину окружности по радиусу r.

    Пример: perimeter(2) возвращает примерно 12.57.
    """
    return 2 * math.pi * r