import pytest

from app.models import Booking
from app.services import calculate_total, create_booking
from app.storage import add_booking, clear_bookings, get_bookings


def test_price_without_discount():
    assert calculate_total(2500, 1) == 2500


def test_price_for_two_tickets():
    assert calculate_total(2500, 2) == 5000


def test_discount_for_three_tickets():
    assert calculate_total(2500, 3) == 6750


def test_discount_for_four_tickets():
    assert calculate_total(2500, 4) == 9000


def test_discount_for_five_tickets():
    assert calculate_total(2500, 5) == 10000


def test_invalid_price():
    with pytest.raises(ValueError):
        calculate_total(0, 2)


def test_invalid_quantity():
    with pytest.raises(ValueError):
        calculate_total(2500, 0)


def test_create_booking():
    booking = create_booking("Alex", "Avatar", 2500, 2)

    assert booking.name == "Alex"
    assert booking.movie == "Avatar"
    assert booking.quantity == 2
    assert booking.total == 5000


def test_empty_name():
    with pytest.raises(ValueError):
        create_booking("", "Avatar", 2500, 2)


def test_add_booking():
    clear_bookings()

    booking = Booking("Alex", "Avatar", 2, 5000)
    add_booking(booking)

    assert len(get_bookings()) == 1
    assert get_bookings()[0].name == "Alex"

    clear_bookings()
