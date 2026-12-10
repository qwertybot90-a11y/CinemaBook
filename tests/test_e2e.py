from threading import Thread

import pytest
from playwright.sync_api import sync_playwright
from werkzeug.serving import make_server

from app.main import app
from app.storage import clear_bookings


@pytest.fixture(scope="module")
def browser_page():
    clear_bookings()

    server = make_server("127.0.0.1", 5001, app)
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()

    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            page = browser.new_page()
            yield page
            browser.close()
    finally:
        server.shutdown()
        thread.join()


def test_homepage_opens(browser_page):
    browser_page.goto("http://127.0.0.1:5001")

    assert browser_page.title() == "CinemaBook"
    assert browser_page.get_by_text("Фильмы в прокате").is_visible()


def test_booking_form(browser_page):
    browser_page.goto("http://127.0.0.1:5001")

    browser_page.locator("#name").fill("Alex")
    browser_page.locator("#movie_id").select_option("1")
    browser_page.locator("#quantity").fill("2")
    browser_page.get_by_role("button", name="Забронировать").click()

    assert browser_page.get_by_text("Бронирование успешно создано!").is_visible()

    assert browser_page.get_by_text("Alex").is_visible()
