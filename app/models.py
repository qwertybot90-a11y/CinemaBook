from dataclasses import dataclass


@dataclass
class Movie:
    id: int
    name: str
    genre: str
    price: int
    image: str


@dataclass
class Booking:
    name: str
    movie: str
    quantity: int
    total: float
