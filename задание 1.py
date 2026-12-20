TAX_RATE = 0.13  # Налоговая ставка 13%


def calculate_taxes(income: float) -> tuple[float, float]:
    """
    Рассчитывает сумму налога и доход после вычета налога.

    Args:
        income (float): Годовой доход пользователя.

    Returns:
        tuple[float, float]: Кортеж из (сумма налога, доход на руки).
    """
    tax_amount = income * TAX_RATE
    net_income = income - tax_amount
    return tax_amount, net_income


def main():
    """Основная программа для расчета подоходного налога."""
    income = float(input("Введите ваш годовой доход: "))
    tax_amount, net_income = calculate_taxes(income)

    print(f"Общая сумма дохода: {income:,.2f} руб.")
    print(f"Сумма рассчитанного налога: {tax_amount:,.2f} руб.")
    print(f"Сумма «на руки» после вычета налога: {net_income:,.2f} руб.")


if __name__ == "__main__":
    main()