FUEL_PRICE_PER_LITER = 49.5  # Цена бензина за литр


def calculate_trip_fuel(distance_km: float, consumption_per_100km: float) -> float:
    """
    Рассчитывает необходимое количество бензина для поездки.

    Args:
        distance_km (float): Расстояние поездки в километрах.
        consumption_per_100km (float): Расход машины на 100 км в литрах.

    Returns:
        float: Необходимое количество литров бензина.
    """
    return distance_km * (consumption_per_100km / 100)


def calculate_trip_cost(fuel_liters: float) -> float:
    """
    Рассчитывает стоимость поездки по количеству литров и цене за литр.

    Args:
        fuel_liters (float): Необходимое количество литров бензина.

    Returns:
        float: Итоговая стоимость поездки.
    """
    return fuel_liters * FUEL_PRICE_PER_LITER


def main():
    """Основная программа калькулятора поездки на такси."""
    distance_km = float(input("Какое расстояние (км)? "))
    consumption_per_100km = float(
        input("Сколько литров на 100 км ест машина? ")
    )

    total_fuel = calculate_trip_fuel(distance_km, consumption_per_100km)
    total_cost = calculate_trip_cost(total_fuel)

    print(f"Необходимо бензина: {total_fuel:.2f} л")
    print(f"Итоговая стоимость: {total_cost:.2f} руб.")


if __name__ == "__main__":
    main()