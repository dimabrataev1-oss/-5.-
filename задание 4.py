import math

PI = math.pi  # Число Пи


def calculate_rectangle_area(width: float, height: float) -> float:
    """
    Вычисляет площадь прямоугольника.

    Args:
        width (float): Ширина прямоугольника.
        height (float): Высота прямоугольника.

    Returns:
        float: Площадь прямоугольника.
    """
    return width * height


def calculate_circle_area(radius: float) -> float:
    """
    Вычисляет площадь круга.

    Args:
        radius (float): Радиус круга.

    Returns:
        float: Площадь круга.
    """
    return PI * (radius ** 2)


def main():
    """Основная программа для расчета площадей фигур."""
    # Прямоугольник
    width, height = map(
        float, input("Введите ширину и высоту прямоугольника через пробел: ").split()
    )
    rect_area = calculate_rectangle_area(width, height)
    print(f"Площадь прямоугольника: {rect_area:.2f}")

    # Круг
    radius = float(input("Введите радиус круга: "))
    circle_area = calculate_circle_area(radius)
    print(f"Площадь круга: {circle_area:.2f}")


if __name__ == "__main__":
    main()