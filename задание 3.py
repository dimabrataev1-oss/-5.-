USD_TO_RUB = 95.50  # Курс доллара к рублю


def convert_usd_to_rub(amount_usd: float) -> float:
    """
    Конвертирует сумму из долларов США в рубли.

    Args:
        amount_usd (float): Сумма в долларах.

    Returns:
        float: Сумма в рублях.
    """
    return amount_usd * USD_TO_RUB


def main():
    """Основная программа конвертера валют."""
    amount_usd = float(input("Введите сумму в долларах США: "))
    amount_rub = convert_usd_to_rub(amount_usd)
    print(f"{amount_usd:,.2f} USD = {amount_rub:,.2f} руб.")


if __name__ == "__main__":
    main()