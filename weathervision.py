
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# =====================================
# WEATHER VISION
# Weather Monitoring Application
# =====================================

BG = "#101827"
CARD = "#1D2B40"
BLUE = "#38BDF8"
WHITE = "#F8FAFC"
GRAY = "#94A3B8"

weather_data = {
    "shymkent": {
        "city": "Шымкент",
        "temp": 24,
        "condition": "Күн ашық",
        "humidity": 35,
        "wind": 12,
        "icon": "☀"
    },
    "almaty": {
        "city": "Алматы",
        "temp": 18,
        "condition": "Бұлтты",
        "humidity": 55,
        "wind": 9,
        "icon": "☁"
    },
    "astana": {
        "city": "Астана",
        "temp": 12,
        "condition": "Желді",
        "humidity": 48,
        "wind": 22,
        "icon": "🌬"
    },
    "karaganda": {
        "city": "Қарағанды",
        "temp": 15,
        "condition": "Жартылай бұлтты",
        "humidity": 42,
        "wind": 14,
        "icon": "⛅"
    }
}

root = tk.Tk()
root.title("WeatherVision")
root.geometry("700x650")
root.configure(bg=BG)
root.resizable(False, False)


def search_weather():
    city = city_entry.get().strip().lower()

    if not city:
        messagebox.showwarning(
            "Ескерту",
            "Қала атауын енгізіңіз!"
        )
        return

    if city not in weather_data:
        messagebox.showerror(
            "Қате",
            "Бұл қала демонстрациялық базада жоқ!"
        )
        return

    data = weather_data[city]

    city_label.config(text=data["city"])
    temperature_label.config(
        text=f'{data["temp"]}°C'
    )
    condition_label.config(
        text=data["condition"]
    )
    icon_label.config(text=data["icon"])

    humidity_label.config(
        text=f'{data["humidity"]}%'
    )
    wind_label.config(
        text=f'{data["wind"]} км/сағ'
    )

    time_label.config(
        text="Сұрау уақыты: " +
        datetime.now().strftime("%H:%M:%S")
    )


def show_cities():
    cities = "\n".join(
        data["city"]
        for data in weather_data.values()
    )

    messagebox.showinfo(
        "Қолжетімді қалалар",
        cities
    )


# HEADER

tk.Label(
    root,
    text="WEATHERVISION",
    font=("Arial", 27, "bold"),
    fg=BLUE,
    bg=BG
).pack(pady=(25, 5))

tk.Label(
    root,
    text="Ауа райын бақылау жүйесі",
    font=("Arial", 12),
    fg=GRAY,
    bg=BG
).pack()

# SEARCH

search_frame = tk.Frame(root, bg=BG)
search_frame.pack(pady=25)

city_entry = tk.Entry(
    search_frame,
    font=("Arial", 13),
    width=27,
    bg=CARD,
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat"
)
city_entry.pack(side="left", ipady=12, padx=7)

city_entry.insert(0, "shymkent")

tk.Button(
    search_frame,
    text="ІЗДЕУ",
    command=search_weather,
    font=("Arial", 10, "bold"),
    bg=BLUE,
    fg=BG,
    relief="flat",
    cursor="hand2"
).pack(side="left", ipady=11, ipadx=15)

# WEATHER CARD

main_card = tk.Frame(
    root,
    bg=CARD,
    padx=30,
    pady=20
)
main_card.pack(padx=45, fill="x")

city_label = tk.Label(
    main_card,
    text="Шымкент",
    font=("Arial", 21, "bold"),
    fg=WHITE,
    bg=CARD
)
city_label.pack(pady=5)

icon_label = tk.Label(
    main_card,
    text="☀",
    font=("Arial", 55),
    fg=BLUE,
    bg=CARD
)
icon_label.pack()

temperature_label = tk.Label(
    main_card,
    text="24°C",
    font=("Arial", 43, "bold"),
    fg=WHITE,
    bg=CARD
)
temperature_label.pack()

condition_label = tk.Label(
    main_card,
    text="Күн ашық",
    font=("Arial", 14),
    fg=BLUE,
    bg=CARD
)
condition_label.pack(pady=5)

# DETAILS

details = tk.Frame(root, bg=BG)
details.pack(pady=25)

humidity_card = tk.Frame(
    details,
    bg=CARD,
    width=240,
    height=110
)
humidity_card.pack(side="left", padx=10)
humidity_card.pack_propagate(False)

tk.Label(
    humidity_card,
    text="ЫЛҒАЛДЫЛЫҚ",
    font=("Arial", 10, "bold"),
    fg=GRAY,
    bg=CARD
).pack(pady=(18, 5))

humidity_label = tk.Label(
    humidity_card,
    text="35%",
    font=("Arial", 22, "bold"),
    fg=BLUE,
    bg=CARD
)
humidity_label.pack()

wind_card = tk.Frame(
    details,
    bg=CARD,
    width=240,
    height=110
)
wind_card.pack(side="left", padx=10)
wind_card.pack_propagate(False)

tk.Label(
    wind_card,
    text="ЖЕЛ ЖЫЛДАМДЫҒЫ",
    font=("Arial", 10, "bold"),
    fg=GRAY,
    bg=CARD
).pack(pady=(18, 5))

wind_label = tk.Label(
    wind_card,
    text="12 км/сағ",
    font=("Arial", 22, "bold"),
    fg=BLUE,
    bg=CARD
)
wind_label.pack()

# BUTTONS

tk.Button(
    root,
    text="Қолжетімді қалалар",
    command=show_cities,
    font=("Arial", 11, "bold"),
    bg="#263B55",
    fg=WHITE,
    relief="flat",
    cursor="hand2"
).pack(ipadx=25, ipady=10)

time_label = tk.Label(
    root,
    text="Сұрау уақыты: --:--:--",
    font=("Arial", 9),
    fg=GRAY,
    bg=BG
)
time_label.pack(pady=20)

tk.Label(
    root,
    text="WEATHERVISION | PYTHON PROJECT",
    font=("Arial", 9),
    fg=GRAY,
    bg=BG
).pack(side="bottom", pady=12)

# INITIAL DATA

search_weather()

root.mainloop()
