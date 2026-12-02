from textual.app import App, ComposeResult
from textual.containers import Horizontal
from textual.widgets import Header, Footer, TabbedContent, TabPane, Input, Button, DataTable, Label


class CinemaApp(App):
    TITLE = "Cinema Management System (4-26)"
    CSS = """
    Screen { background: $surface; }
    .form-row { height: auto; margin: 1 0; align: left middle; }
    Input { width: 1fr; margin-right: 1; }
    Button { margin-right: 1; }
    DataTable { height: 1fr; margin-top: 1; border: solid $primary; }
    #status { dock: bottom; height: 1; background: $primary-darken-2; color: $text; padding: 0 1; }
    """

    def __init__(self):
        super().__init__()
        self.movies = []
        self.halls = []
        self.sessions = []
        self.bookings = []

    def compose(self) -> ComposeResult:
        yield Header()
        with TabbedContent():
            with TabPane("Фильмы"):
                with Horizontal(classes="form-row"):
                    yield Input(placeholder="Название фильма", id="m-title")
                    yield Input(placeholder="Жанр", id="m-genre")
                    yield Input(placeholder="Длительность (мин)", id="m-duration")
                    yield Button("Добавить", variant="success", id="btn-add-movie")
                with Horizontal(classes="form-row"):
                    yield Input(placeholder="ID фильма", id="m-del-id")
                    yield Button("Удалить", variant="error", id="btn-del-movie")
                yield DataTable(id="table-movies")

            with TabPane("Кинозалы"):
                with Horizontal(classes="form-row"):
                    yield Input(placeholder="Название зала", id="h-name")
                    yield Input(placeholder="Рядов", id="h-rows")
                    yield Input(placeholder="Мест в ряду", id="h-seats")
                    yield Button("Добавить зал", variant="success", id="btn-add-hall")
                with Horizontal(classes="form-row"):
                    yield Input(placeholder="ID зала", id="h-del-id")
                    yield Button("Удалить зал", variant="error", id="btn-del-hall")
                yield DataTable(id="table-halls")

            with TabPane("Сеансы"):
                with Horizontal(classes="form-row"):
                    yield Input(placeholder="ID фильма", id="s-movie-id")
                    yield Input(placeholder="ID зала", id="s-hall-id")
                    yield Input(placeholder="Дата", id="s-date")
                    yield Input(placeholder="Время", id="s-time")
                    yield Button("Создать", variant="success", id="btn-add-session")
                yield DataTable(id="table-sessions")

            with TabPane("Бронирование"):
                with Horizontal(classes="form-row"):
                    yield Input(placeholder="ID сеанса", id="b-session-id")
                    yield Input(placeholder="Имя клиента", id="b-name")
                    yield Input(placeholder="Ряд", id="b-row")
                    yield Input(placeholder="Место", id="b-seat")
                    yield Button("Забронировать", variant="success", id="btn-add-booking")
                with Horizontal(classes="form-row"):
                    yield Input(placeholder="ID брони", id="b-del-id")
                    yield Button("Отменить", variant="error", id="btn-del-booking")
                yield DataTable(id="table-bookings")

        yield Label("Готово к работе.", id="status")
        yield Footer()

    def on_mount(self) -> None:
        self.query_one("#table-movies", DataTable).add_columns("ID", "Название", "Жанр", "Мин")
        self.query_one("#table-halls", DataTable).add_columns("ID", "Название", "Рядов", "Мест в ряду", "Всего")
        self.query_one("#table-sessions", DataTable).add_columns("ID", "Фильм", "Зал", "Дата", "Время")
        self.query_one("#table-bookings", DataTable).add_columns("ID", "Сеанс", "Клиент", "Ряд", "Место")

    def set_status(self, text: str) -> None:
        self.query_one("#status", Label).update(text)

    def refresh_tables(self) -> None:
        tm = self.query_one("#table-movies", DataTable)
        tm.clear()
        for m in self.movies:
            tm.add_row(str(m["id"]), m["title"], m["genre"], str(m["duration"]))

        th = self.query_one("#table-halls", DataTable)
        th.clear()
        for h in self.halls:
            th.add_row(str(h["id"]), h["name"], str(h["rows"]), str(h["seats_per_row"]), str(h["rows"] * h["seats_per_row"]))

        ts = self.query_one("#table-sessions", DataTable)
        ts.clear()
        for s in self.sessions:
            mt = next((m["title"] for m in self.movies if m["id"] == s["movie_id"]), str(s["movie_id"]))
            hn = next((h["name"] for h in self.halls if h["id"] == s["hall_id"]), str(s["hall_id"]))
            ts.add_row(str(s["id"]), mt, hn, s["date"], s["time"])

        tb = self.query_one("#table-bookings", DataTable)
        tb.clear()
        for b in self.bookings:
            tb.add_row(str(b["id"]), str(b["session_id"]), b["customer_name"], str(b["row"]), str(b["seat"]))

    def on_button_pressed(self, event: Button.Pressed) -> None:
        bid = event.button.id

        if bid == "btn-add-movie":
            t = self.query_one("#m-title", Input).value.strip()
            g = self.query_one("#m-genre", Input).value.strip()
            d = self.query_one("#m-duration", Input).value.strip()
            if not t or not g or not d.isdecimal() or int(d) <= 0:
                return self.set_status("Ошибка: проверьте поля фильма.")
            nid = max([m["id"] for m in self.movies], default=0) + 1
            self.movies.append({"id": nid, "title": t, "genre": g, "duration": int(d)})
            for i in ("#m-title", "#m-genre", "#m-duration"):
                self.query_one(i, Input).value = ""
            self.refresh_tables()
            self.set_status(f"Фильм '{t}' добавлен (ID: {nid}).")

        elif bid == "btn-del-movie":
            d = self.query_one("#m-del-id", Input).value.strip()
            if not d.isdecimal():
                return self.set_status("Ошибка: введите ID фильма.")
            for i, m in enumerate(self.movies):
                if m["id"] == int(d):
                    self.movies.pop(i)
                    self.query_one("#m-del-id", Input).value = ""
                    self.refresh_tables()
                    return self.set_status("Фильм удалён.")
            self.set_status("Фильм не найден.")

        elif bid == "btn-add-hall":
            n = self.query_one("#h-name", Input).value.strip()
            r = self.query_one("#h-rows", Input).value.strip()
            s = self.query_one("#h-seats", Input).value.strip()
            if not n or not r.isdecimal() or not s.isdecimal() or int(r) <= 0 or int(s) <= 0:
                return self.set_status("Ошибка: проверьте поля зала.")
            nid = max([h["id"] for h in self.halls], default=0) + 1
            self.halls.append({"id": nid, "name": n, "rows": int(r), "seats_per_row": int(s)})
            for i in ("#h-name", "#h-rows", "#h-seats"):
                self.query_one(i, Input).value = ""
            self.refresh_tables()
            self.set_status(f"Зал '{n}' добавлен (ID: {nid}).")

        elif bid == "btn-del-hall":
            d = self.query_one("#h-del-id", Input).value.strip()
            if not d.isdecimal():
                return self.set_status("Ошибка: введите ID зала.")
            for i, h in enumerate(self.halls):
                if h["id"] == int(d):
                    self.halls.pop(i)
                    self.query_one("#h-del-id", Input).value = ""
                    self.refresh_tables()
                    return self.set_status("Зал удалён.")
            self.set_status("Зал не найден.")

        elif bid == "btn-add-session":
            ms = self.query_one("#s-movie-id", Input).value.strip()
            hs = self.query_one("#s-hall-id", Input).value.strip()
            dt = self.query_one("#s-date", Input).value.strip()
            tm = self.query_one("#s-time", Input).value.strip()
            if not ms.isdecimal() or not hs.isdecimal() or not dt or not tm:
                return self.set_status("Ошибка: заполните все поля сеанса.")
            mid, hid = int(ms), int(hs)
            if not any(m["id"] == mid for m in self.movies) or not any(h["id"] == hid for h in self.halls):
                return self.set_status("Ошибка: фильм или зал не найден.")
            nid = max([s["id"] for s in self.sessions], default=0) + 1
            self.sessions.append({"id": nid, "movie_id": mid, "hall_id": hid, "date": dt, "time": tm})
            for i in ("#s-movie-id", "#s-hall-id", "#s-date", "#s-time"):
                self.query_one(i, Input).value = ""
            self.refresh_tables()
            self.set_status(f"Сеанс создан (ID: {nid}).")

        elif bid == "btn-add-booking":
            ss = self.query_one("#b-session-id", Input).value.strip()
            nm = self.query_one("#b-name", Input).value.strip()
            rs = self.query_one("#b-row", Input).value.strip()
            st = self.query_one("#b-seat", Input).value.strip()
            if not ss.isdecimal() or not nm or not rs.isdecimal() or not st.isdecimal():
                return self.set_status("Ошибка: заполните все поля брони.")
            sid, row, seat = int(ss), int(rs), int(st)
            ses = next((s for s in self.sessions if s["id"] == sid), None)
            if not ses:
                return self.set_status("Ошибка: сеанс не найден.")
            hall = next((h for h in self.halls if h["id"] == ses["hall_id"]), None)
            if not hall or row < 1 or row > hall["rows"] or seat < 1 or seat > hall["seats_per_row"]:
                return self.set_status("Ошибка: место вне пределов зала.")
            if any(b["session_id"] == sid and b["row"] == row and b["seat"] == seat for b in self.bookings):
                return self.set_status("Ошибка: место уже занято.")
            nid = max([b["id"] for b in self.bookings], default=0) + 1
            self.bookings.append({"id": nid, "session_id": sid, "customer_name": nm, "row": row, "seat": seat})
            for i in ("#b-session-id", "#b-name", "#b-row", "#b-seat"):
                self.query_one(i, Input).value = ""
            self.refresh_tables()
            self.set_status(f"Бронь добавлена (ID: {nid}).")

        elif bid == "btn-del-booking":
            d = self.query_one("#b-del-id", Input).value.strip()
            if not d.isdecimal():
                return self.set_status("Ошибка: введите ID брони.")
            for i, b in enumerate(self.bookings):
                if b["id"] == int(d):
                    self.bookings.pop(i)
                    self.query_one("#b-del-id", Input).value = ""
                    self.refresh_tables()
                    return self.set_status("Бронь отменена.")
            self.set_status("Бронь не найдена.")


if __name__ == "__main__":
    CinemaApp().run()

