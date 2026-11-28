def add_session(sessions, movies, halls):
    if not movies:
        print("Фильмов пока нет. Сначала добавьте фильм.")
        return
    if not halls:
        print("Залов пока нет. Сначала добавьте зал.")
        return

    print("Доступные фильмы:")
    for movie in movies:
        print("ID:", movie["id"], "| Название:", movie["title"])

    print("Доступные залы:")
    for hall in halls:
        print("ID:", hall["id"], "| Название:", hall["name"])

    movie_id = input("Введите ID фильма: ").strip()
    if not movie_id.isdecimal():
        print("Неверный ID фильма.")
        return
    try:
        movie_id = int(movie_id)
    except ValueError:
        print("Неверный ID фильма.")
        return

    selected_movie = None
    for movie in movies:
        if movie["id"] == movie_id:
            selected_movie = movie
            break
    if selected_movie is None:
        print("Фильм не найден.")
        return

    hall_id = input("Введите ID зала: ").strip()
    if not hall_id.isdecimal():
        print("Неверный ID зала.")
        return
    try:
        hall_id = int(hall_id)
    except ValueError:
        print("Неверный ID зала.")
        return

    selected_hall = None
    for hall in halls:
        if hall["id"] == hall_id:
            selected_hall = hall
            break
    if selected_hall is None:
        print("Зал не найден.")
        return

    date = input("Введите дату (ГГГГ-ММ-ДД): ").strip()
    if not date:
        print("Дата не должна быть пустой.")
        return

    time = input("Введите время (ЧЧ:ММ): ").strip()
    if not time:
        print("Время не должно быть пустым.")
        return

    session_id = 1
    for session in sessions:
        if session["id"] >= session_id:
            session_id = session["id"] + 1

    sessions.append({
        "id": session_id,
        "movie_id": movie_id,
        "hall_id": hall_id,
        "date": date,
        "time": time
    })
    print("Сеанс создан. ID:", session_id)


def show_sessions(sessions, movies, halls):
    if not sessions:
        print("Сеансов пока нет.")
        return

    for session in sessions:
        movie_title = "Фильм не найден"
        for movie in movies:
            if movie["id"] == session["movie_id"]:
                movie_title = movie["title"]
                break

        hall_name = "Зал не найден"
        for hall in halls:
            if hall["id"] == session["hall_id"]:
                hall_name = hall["name"]
                break

        print("ID:", session["id"], "| Фильм:", movie_title,
              "| Зал:", hall_name, "| Дата:", session["date"],
              "| Время:", session["time"])
