def add_hall(halls):
    name = input("Введите название зала: ").strip()
    if not name:
        print("Ошибка: название зала не может быть пустым.")
        return

    try:
        rows = int(input("Введите количество рядов: "))
        seats_per_row = int(input("Введите количество мест в ряду: "))
    except ValueError:
        print("Ошибка: количество рядов и мест должно быть целым числом.")
        return

    if rows <= 0 or seats_per_row <= 0:
        print("Ошибка: количество рядов и мест должно быть больше нуля.")
        return

    new_id = max([h["id"] for h in halls], default=0) + 1
    hall = {
        "id": new_id,
        "name": name,
        "rows": rows,
        "seats_per_row": seats_per_row
    }
    halls.append(hall)
    print(f"Зал '{name}' успешно добавлен (ID: {new_id}, вместимость: {rows * seats_per_row} мест).")



def show_halls(halls):
    if not halls:
        print("Список кинозалов пуст.")
        return

    print("\n--- Список кинозалов ---")
    for h in halls:
        total_seats = h["rows"] * h["seats_per_row"]
        print(f"ID: {h['id']} | Название: {h['name']} | Рядов: {h['rows']} | Мест в ряду: {h['seats_per_row']} (Всего: {total_seats})")




def delete_hall(halls):
    if not halls:
        print("Список кинозалов пуст, удалять нечего.")
        return

    try:
        hall_id = int(input("Введите ID зала для удаления: "))
    except ValueError:
        print("Ошибка: ID зала должен быть числом.")
        return

    for i, h in enumerate(halls):
        if h["id"] == hall_id:
            removed = halls.pop(i)
            print(f"Зал '{removed['name']}' (ID: {removed['id']}) удалён.")
            return

    print("Ошибка: зал с таким ID не найден.")
