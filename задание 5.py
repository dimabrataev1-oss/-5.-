DENOMINATIONS = [5000, 2000, 1000, 500, 200, 100]  # Доступные номиналы купюр


def calculate_banknotes(amount: int) -> dict[int, int]:
    """
    Рассчитывает количество купюр каждого номинала для выдачи суммы.

    Args:
        amount (int): Сумма для снятия (кратная 100).

    Returns:
        dict[int, int]: Словарь {номинал: количество купюр}.
    """
    result = {}
    remaining = amount
    for denomination in DENOMINATIONS:
        count = remaining // denomination
        if count > 0:
            result[denomination] = count
            remaining %= denomination
    return result


def main():
    """Основная программа имитации работы банкомата."""
    amount = int(input("Введите сумму для снятия (кратную 100): "))
    
    if amount % 100 != 0 or amount <= 0:
        print("Ошибка: сумма должна быть положительной и кратной 100.")
        return

    banknotes = calculate_banknotes(amount)
    print("Отчет о выдаче купюр:")
    for denomination in DENOMINATIONS:
        count = banknotes.get(denomination, 0)
        if count > 0:
            print(f"Купюры {denomination} руб.: {count} шт.")


if __name__ == "__main__":
    main()