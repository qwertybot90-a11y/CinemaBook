"""Модели данных приложения CinemaBook."""

from dataclasses import dataclass


@dataclass
class Movie:
    """Хранит информацию о фильме."""

    id: int
    name: str
    genre: str
    price: int
    image: str


@dataclass
class Booking:
    """Хранит информацию о бронировании билетов."""

    name: str
    movie: str
    quantity: int
    total: float
