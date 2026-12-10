"""Точка входа веб-приложения CinemaBook."""

from flask import Flask, flash, redirect, render_template, request, url_for

from app.models import Movie
from app.services import create_booking
from app.storage import add_booking, get_bookings

app = Flask(__name__)
app.secret_key = "cinemabook-secret-key"


MOVIES = [
    Movie(1, "Avatar: The Way of Water", "Фантастика", 2500, ""),
    Movie(2, "Spider-Man", "Боевик", 2000, ""),
    Movie(3, "Inside Out 2", "Мультфильм", 1800, ""),
    Movie(4, "Interstellar", "Фантастика", 2200, ""),
]


@app.route("/")
def index():
    """Отображает главную страницу и список бронирований."""
    return render_template(
        "index.html",
        movies=MOVIES,
        bookings=get_bookings(),
    )


@app.route("/book", methods=["POST"])
def book():
    """Обрабатывает отправку формы бронирования."""
    try:
        name = request.form.get("name", "")
        movie_id = int(request.form.get("movie_id", "0"))
        quantity = int(request.form.get("quantity", "0"))

        movie = next(
            (item for item in MOVIES if item.id == movie_id),
            None,
        )

        if movie is None:
            raise ValueError("Выберите существующий фильм")

        booking = create_booking(
            name=name,
            movie=movie.name,
            price=movie.price,
            quantity=quantity,
        )

        add_booking(booking)
        flash("Бронирование успешно создано!")

    except (ValueError, TypeError):
        flash("Проверьте введённые данные")

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
