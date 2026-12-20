def calculate_bmi(weight: float, height: float) -> float:
    """
    Вычисляет индекс массы тела (ИМТ).

    Args:
        weight (float): Вес в килограммах.
        height (float): Рост в метрах.

    Returns:
        float: Рассчитанный индекс массы тела.
    """
    return weight / (height * height)


def main():
    """Основная программа для расчета ИМТ."""
    print("Введите ваш вес (кг) и рост (м) через пробел:")
    weight, height = map(float, input().split())

    bmi = calculate_bmi(weight, height)
    print(f"Ваш Индекс Массы Тела (ИМТ) составляет: {bmi:.1f}")


if __name__ == "__main__":
    main()