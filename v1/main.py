from flask import Flask, render_template, request, redirect

app = Flask(__name__)

movies = [
    {
        "id": 1,
        "name": "Аватар: Путь воды",
        "genre": "Фантастика",
        "price": 2500,
        "image": "https://image.tmdb.org/t/p/w500/t6HIqrRAclMCA60NsSmeqe9RmNV.jpg",
    },
    {
        "id": 2,
        "name": "Человек-паук",
        "genre": "Боевик",
        "price": 2000,
        "image": "https://image.tmdb.org/t/p/w500/1g0dhYtq4irTY1GPXvft6k4YLjm.jpg",
    },
    {
        "id": 3,
        "name": "Головоломка 2",
        "genre": "Мультфильм",
        "price": 1800,
        "image": "https://image.tmdb.org/t/p/w500/vpnVM9B6NMmQpWeZvzLvDESb2QY.jpg",
    },
    {
        "id": 4,
        "name": "Интерстеллар",
        "genre": "Фантастика",
        "price": 2200,
        "image": "https://image.tmdb.org/t/p/w500/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg",
    },
]

bookings = []


@app.route("/")
def home():
    return render_template("index.html", movies=movies, bookings=bookings)


@app.route("/book", methods=["POST"])
def book():
    name = request.form.get("name")
    movie_id = request.form.get("movie_id")
    quantity = request.form.get("quantity")

    if not name or not movie_id or not quantity:
        return "Заполните все поля!"

    movie_id = int(movie_id)
    quantity = int(quantity)

    selected_movie = None

    for movie in movies:
        if movie["id"] == movie_id:
            selected_movie = movie

    if selected_movie is None:
        return "Фильм не найден!"

    if quantity <= 0:
        return "Неверное количество билетов!"

    total = selected_movie["price"] * quantity

    if quantity >= 5:
        total = total * 0.8
    elif quantity >= 3:
        total = total * 0.9

    booking = {
        "name": name,
        "movie": selected_movie["name"],
        "quantity": quantity,
        "total": round(total, 2),
    }

    bookings.append(booking)

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
