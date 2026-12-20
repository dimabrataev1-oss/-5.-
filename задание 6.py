import math


def calculate_distance(x1: float, y1: float, x2: float, y2: float) -> float:
    """
    Вычисляет евклидово расстояние между двумя точками.

    Args:
        x1, y1 (float): Координаты первой точки.
        x2, y2 (float): Координаты второй точки.

    Returns:
        float: Расстояние между точками.
    """
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def calculate_triangle_area(a: float, b: float, c: float) -> float:
    """
    Вычисляет площадь треугольника по трем сторонам по формуле Герона.

    Args:
        a, b, c (float): Длины сторон треугольника.

    Returns:
        float: Площадь треугольника.
    """
    semiperimeter = (a + b + c) / 2
    return math.sqrt(
        semiperimeter * (semiperimeter - a) * (semiperimeter - b) * (semiperimeter - c)
    )


def main():
    """Основная программа для вычисления площади треугольника по координатам."""
    print("Введите координаты точки A (x y):")
    xa, ya = map(float, input().split())
    print("Введите координаты точки B (x y):")
    xb, yb = map(float, input().split())
    print("Введите координаты точки C (x y):")
    xc, yc = map(float, input().split())

    side_a = calculate_distance(xb, yb, xc, yc)
    side_b = calculate_distance(xa, ya, xc, yc)
    side_c = calculate_distance(xa, ya, xb, yb)

    area = calculate_triangle_area(side_a, side_b, side_c)
    print(f"Итоговая площадь треугольника: {area:.2f}")


if __name__ == "__main__":
    main()