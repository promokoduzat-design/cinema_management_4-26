def add_movie(movies):
    title = input("Введите название фильма: ").strip()
    if not title:
        print("Ошибка: название фильма не может быть пустым.")
        return

    genre = input("Введите жанр фильма: ").strip()
    if not genre:
        print("Ошибка: жанр фильма не может быть пустым.")
        return

    try:
        duration = int(input("Введите продолжительность фильма (в минутах): "))
    except ValueError:
        print("Ошибка: продолжительность должна быть целым числом.")
        return

    if duration <= 0:
        print("Ошибка: продолжительность должна быть больше нуля.")
        return

    new_id = max([m["id"] for m in movies], default=0) + 1
    movie = {
        "id": new_id,
        "title": title,
        "genre": genre,
        "duration": duration
    }
    movies.append(movie)
    print(f"Фильм '{title}' успешно добавлен (ID: {new_id}).")



def show_movies(movies):
    if not movies:
        print("Список фильмов пуст.")
        return

    print("\n--- Список фильмов ---")
    for m in movies:
        print(f"ID: {m['id']} | Название: {m['title']} | Жанр: {m['genre']} | Длительность: {m['duration']} мин.")



def delete_movie(movies):
    if not movies:
        print("Список фильмов пуст, удалять нечего.")
        return

    try:
        movie_id = int(input("Введите ID фильма для удаления: "))
    except ValueError:
        print("Ошибка: ID фильма должен быть числом.")
        return

    for i, m in enumerate(movies):
        if m["id"] == movie_id:
            removed = movies.pop(i)
            print(f"Фильм '{removed['title']}' (ID: {removed['id']}) удалён.")
            return

    print("Ошибка: фильм с таким ID не найден.")

