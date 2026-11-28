def add_session(sessions, movies, halls):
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
    movie_id = int(movie_id)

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
    hall_id = int(hall_id)

    selected_hall = None
    for hall in halls:
        if hall["id"] == hall_id:
            selected_hall = hall
            break
    if selected_hall is None:
        print("Зал не найден.")
        return

    date = input("Введите дату (ГГГГ-ММ-ДД): ").strip()
    time = input("Введите время (ЧЧ:ММ): ").strip()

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
    pass
