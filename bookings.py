# Разработчик №4 — Касым (kasymlightman)


def add_booking(bookings, sessions, halls):
    if not sessions:
        print("Сеансов пока нет.")
        return

    for session in sessions:
        print("ID:", session["id"], "| Фильм ID:", session["movie_id"],
              "| Зал ID:", session["hall_id"],
              "| Дата:", session["date"], "| Время:", session["time"])

    session_id = input("Введите ID сеанса: ").strip()
    if not session_id.isdecimal():
        print("Неверный ID сеанса.")
        return
    try:
        session_id = int(session_id)
    except ValueError:
        print("Неверный ID сеанса.")
        return

    selected_session = None
    for session in sessions:
        if session["id"] == session_id:
            selected_session = session
            break
    if selected_session is None:
        print("Сеанс не найден.")
        return

    selected_hall = None
    for hall in halls:
        if hall["id"] == selected_session["hall_id"]:
            selected_hall = hall
            break
    if selected_hall is None:
        print("Зал сеанса не найден.")
        return

    customer_name = input("Введите имя клиента: ").strip()
    if not customer_name:
        print("Имя клиента не должно быть пустым.")
        return

    row = input("Введите номер ряда: ").strip()
    if not row.isdecimal():
        print("Неверный номер ряда.")
        return
    try:
        row = int(row)
    except ValueError:
        print("Неверный номер ряда.")
        return
    if row < 1 or row > selected_hall["rows"]:
        print("Номер ряда вне пределов зала.")
        return

    seat = input("Введите номер места: ").strip()
    if not seat.isdecimal():
        print("Неверный номер места.")
        return
    try:
        seat = int(seat)
    except ValueError:
        print("Неверный номер места.")
        return
    if seat < 1 or seat > selected_hall["seats_per_row"]:
        print("Номер места вне пределов зала.")
        return

    for booking in bookings:
        if (booking["session_id"] == session_id
                and booking["row"] == row and booking["seat"] == seat):
            print("Это место уже забронировано на выбранный сеанс.")
            return

    booking_id = 1
    for booking in bookings:
        if booking["id"] >= booking_id:
            booking_id = booking["id"] + 1

    bookings.append({
        "id": booking_id,
        "session_id": session_id,
        "customer_name": customer_name,
        "row": row,
        "seat": seat
    })
    print("Бронирование добавлено. ID:", booking_id)


def show_bookings(bookings, sessions):
    if not bookings:
        print("Бронирований пока нет.")
        return

    for booking in bookings:
        print("ID бронирования:", booking["id"],
              "| ID сеанса:", booking["session_id"],
              "| Клиент:", booking["customer_name"],
              "| Ряд:", booking["row"], "| Место:", booking["seat"])
        for session in sessions:
            if session["id"] == booking["session_id"]:
                print("Дата:", session["date"], "| Время:", session["time"])
                break


def cancel_booking(bookings):
    booking_id = input("Введите ID бронирования: ").strip()
    if not booking_id.isdecimal():
        print("Неверный ID бронирования.")
        return
    try:
        booking_id = int(booking_id)
    except ValueError:
        print("Неверный ID бронирования.")
        return

    for booking in bookings:
        if booking["id"] == booking_id:
            bookings.remove(booking)
            print("Бронирование отменено.")
            return
    print("Бронирование не найдено.")
