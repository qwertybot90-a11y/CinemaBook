"""Сервисный слой для расчёта стоимости и создания бронирований."""

from app.models import Booking

DISCOUNTS = {
    1: 0.0,
    3: 0.10,
    5: 0.20,
}


def calculate_total(price: int, quantity: int) -> float:
    """Рассчитывает итоговую стоимость билетов с учётом скидки."""
    if price <= 0:
        raise ValueError("Цена должна быть больше нуля")

    if quantity <= 0:
        raise ValueError("Количество билетов должно быть больше нуля")

    discount_level = max(level for level in DISCOUNTS if quantity >= level)

    discount = DISCOUNTS[discount_level]
    total = price * quantity * (1 - discount)

    return round(total, 2)


def create_booking(
    name: str,
    movie: str,
    price: int,
    quantity: int,
) -> Booking:
    """Проверяет данные и создаёт новое бронирование."""
    if not name.strip():
        raise ValueError("Введите имя")

    if not movie.strip():
        raise ValueError("Выберите фильм")

    total = calculate_total(price, quantity)

    return Booking(
        name=name.strip(),
        movie=movie,
        quantity=quantity,
        total=total,
    )
