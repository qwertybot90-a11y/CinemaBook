from app.models import Booking

bookings: list[Booking] = []


def add_booking(booking: Booking) -> None:
    bookings.append(booking)


def get_bookings() -> list[Booking]:
    return bookings.copy()


def clear_bookings() -> None:
    bookings.clear()
