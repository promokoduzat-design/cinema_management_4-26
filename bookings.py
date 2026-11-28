def add_booking(bookings, sessions, halls):
    if not sessions:
        print("Нет доступных сеансов для бронирования.")
        return

    print("\n--- Доступные сеансы ---")
    for s in sessions:
        print(f"ID: {s['id']} | Фильм ID: {s['movie_id']} | Зал ID: {s['hall_id']} | Дата: {s['date']} | Время: {s['time']}")

    try:
        session_id = int(input("Введите ID сеанса: "))
    except ValueError:
        print("Ошибка: ID сеанса должен быть числом.")
        return

    selected_session = None
    for s in sessions:
        if s["id"] == session_id:
            selected_session = s
            break

    if selected_session is None:
        print("Ошибка: сеанс с таким ID не найден.")
        return

    hall = None
    for h in halls:
        if h["id"] == selected_session["hall_id"]:
            hall = h
            break

    if hall is None:
        print("Ошибка: зал для этого сеанса не найден.")
        return

    customer_name = input("Введите имя клиента: ").strip()
    if not customer_name:
        print("Ошибка: имя клиента не может быть пустым.")
        return

    try:
        row = int(input(f"Введите номер ряда (1-{hall['rows']}): "))
        seat = int(input(f"Введите номер места (1-{hall['seats_per_row']}): "))
    except ValueError:
        print("Ошибка: номер ряда и места должны быть числами.")
        return

    if row < 1 or row > hall["rows"] or seat < 1 or seat > hall["seats_per_row"]:
        print(f"Ошибка: такого места нет в зале (рядов: {hall['rows']}, мест в ряду: {hall['seats_per_row']}).")
        return

    for b in bookings:
        if b["session_id"] == session_id and b["row"] == row and b["seat"] == seat:
            print("Ошибка: это место уже забронировано на данный сеанс.")
            return

    new_id = max([b["id"] for b in bookings], default=0) + 1
    booking = {
        "id": new_id,
        "session_id": session_id,
        "customer_name": customer_name,
        "row": row,
        "seat": seat
    }
    bookings.append(booking)
    print(f"Бронирование успешно создано! ID брони: {new_id}")

def show_bookings(bookings, sessions):
    if not bookings:
        print("Список бронирований пуст.")
        return

    print("\n--- Список бронирований ---")
    for b in bookings:
        session_info = f"Сеанс ID {b['session_id']}"
        for s in sessions:
            if s["id"] == b["session_id"]:
                session_info = f"Сеанс ID {s['id']} ({s['date']} {s['time']}, Зал {s['hall_id']})"
                break
        print(f"Бронь ID: {b['id']} | {session_info} | Клиент: {b['customer_name']} | Ряд: {b['row']}, Место: {b['seat']}")



def cancel_booking(bookings):
    if not bookings:
        print("Список бронирований пуст, отменять нечего.")
        return

    try:
        booking_id = int(input("Введите ID бронирования для отмены: "))
    except ValueError:
        print("Ошибка: ID бронирования должен быть числом.")
        return

    for i, b in enumerate(bookings):
        if b["id"] == booking_id:
            removed = bookings.pop(i)
            print(f"Бронирование ID {removed['id']} для клиента {removed['customer_name']} отменено.")
            return

    print("Ошибка: бронирование с таким ID не найдено.")

