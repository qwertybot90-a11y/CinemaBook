"""Хранилище бронирований в оперативной памяти."""

from app.models import Booking

bookings: list[Booking] = []


def add_booking(booking: Booking) -> None:
    """Добавляет бронирование в хранилище."""
    bookings.append(booking)


def get_bookings() -> list[Booking]:
    """Возвращает копию списка бронирований."""
    return bookings.copy()


def clear_bookings() -> None:
    """Очищает список бронирований."""
    bookings.clear()
