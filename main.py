from movies import add_movie, show_movies, delete_movie
from halls import add_hall, show_halls
from sessions import add_session, show_sessions
from bookings import add_booking, show_bookings, cancel_booking


def main():
    movies = []
    halls = []
    sessions = []
    bookings = []

    while True:
        print("\n===== CINEMA MANAGEMENT SYSTEM =====")
        print("1. Добавить фильм")
        print("2. Показать фильмы")
        print("3. Удалить фильм")
        print("4. Добавить кинозал")
        print("5. Показать кинозалы")
        print("6. Создать сеанс")
        print("7. Показать расписание")
        print("8. Забронировать место")
        print("9. Показать бронирования")
        print("10. Отменить бронирование")
        print("0. Выход")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            add_movie(movies)
        elif choice == "2":
            show_movies(movies)
        elif choice == "3":
            delete_movie(movies)
        elif choice == "4":
            add_hall(halls)
        elif choice == "5":
            show_halls(halls)
        elif choice == "6":
            add_session(sessions, movies, halls)
        elif choice == "7":
            show_sessions(sessions, movies, halls)
        elif choice == "8":
            add_booking(bookings, sessions, halls)
        elif choice == "9":
            show_bookings(bookings, sessions)
        elif choice == "10":
            cancel_booking(bookings)
        elif choice == "0":
            print("До свидания!")
            break
        else:
            print("Неверный пункт меню. Введите число от 0 до 10.")


if __name__ == "__main__":
    main()
