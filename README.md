
import tkinter as tk
from tkinter import messagebox
import secrets
import string
import os

# =====================================
# CYBERGUARD - SECURITY ANALYZER
# =====================================

BG = "#0B1220"
CARD = "#172337"
GREEN = "#00E5A8"
WHITE = "#FFFFFF"
GRAY = "#9CAFC3"

root = tk.Tk()
root.title("CyberGuard | Security Center")
root.geometry("750x720")
root.configure(bg=BG)
root.resizable(False, False)

def check_password():
    password = password_entry.get()

    if not password:
        messagebox.showwarning("Ескерту", "Құпиясөз енгізіңіз!")
        return

    score = 0
    tips = []

    if len(password) >= 8:
        score += 1
    else:
        tips.append("Кемінде 8 таңба пайдаланыңыз.")

    if len(password) >= 12:
        score += 1

    if any(c.isupper() for c in password):
        score += 1
    else:
        tips.append("Бас әріптерді қосыңыз.")

    if any(c.islower() for c in password):
        score += 1
    else:
        tips.append("Кіші әріптерді қосыңыз.")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        tips.append("Сандарды пайдаланыңыз.")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        tips.append("Арнайы символдар қосыңыз.")

    if score <= 2:
        level = "ӘЛСІЗ"
        color = "#EF4444"
    elif score <= 4:
        level = "ОРТАША"
        color = "#F59E0B"
    else:
        level = "КҮШТІ"
        color = GREEN

    result_label.config(
        text=f"ҚАУІПСІЗДІК ДЕҢГЕЙІ: {level}",
        fg=color
    )

    score_label.config(
        text=f"Бағалау: {score}/6"
    )

    advice = "\n".join(tips) if tips else "Құпиясөз талаптарға сай!"

    advice_label.config(text=advice)


def generate_password():
    chars = (
        string.ascii_letters +
        string.digits +
        "!@#$%&*?"
    )

    password = "".join(
        secrets.choice(chars) for _ in range(16)
    )

    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

    check_password()


def analyze_file():
    filename = file_entry.get().strip()

    if not filename:
        messagebox.showwarning(
            "Ескерту",
            "Файл атауын енгізіңіз!"
        )
        return

    extension = os.path.splitext(filename)[1].lower()

    safe_extensions = [
        ".txt", ".pdf", ".jpg",
        ".png", ".docx", ".xlsx"
    ]

    risky_extensions = [
        ".exe", ".bat", ".cmd",
        ".scr", ".vbs", ".ps1"
    ]

    if extension in risky_extensions:
        file_result.config(
            text="НАЗАР АУДАРЫҢЫЗ! "
                 "Бұл орындалатын файл кеңейтімі.",
            fg="#EF4444"
        )

    elif extension in safe_extensions:
        file_result.config(
            text="Кеңейтім кең таралған құжат "
                 "немесе медиа форматы.",
            fg=GREEN
        )

    else:
        file_result.config(
            text="Белгісіз кеңейтім. "
                 "Файлды ашпас бұрын тексеріңіз.",
            fg="#F59E0B"
        )


# HEADER

tk.Label(
    root,
    text="CYBERGUARD",
    font=("Arial", 30, "bold"),
    bg=BG,
    fg=GREEN
).pack(pady=(20, 3))

tk.Label(
    root,
    text="PERSONAL CYBER SECURITY CENTER",
    font=("Arial", 10),
    bg=BG,
    fg=GRAY
).pack(pady=(0, 15))


# PASSWORD CARD

card = tk.Frame(
    root,
    bg=CARD,
    padx=25,
    pady=18
)
card.pack(fill="x", padx=35, pady=8)

tk.Label(
    card,
    text="01  |  PASSWORD SECURITY",
    font=("Arial", 13, "bold"),
    bg=CARD,
    fg=GREEN
).pack(anchor="w", pady=(0, 12))

password_entry = tk.Entry(
    card,
    font=("Consolas", 14),
    bg="#25364C",
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat"
)
password_entry.pack(fill="x", ipady=10)

button_frame = tk.Frame(card, bg=CARD)
button_frame.pack(fill="x", pady=12)

tk.Button(
    button_frame,
    text="ТЕКСЕРУ",
    command=check_password,
    bg=GREEN,
    fg=BG,
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2"
).pack(side="left", ipadx=20, ipady=8, padx=4)

tk.Button(
    button_frame,
    text="ҚҰПИЯСӨЗ ЖАСАУ",
    command=generate_password,
    bg="#30445D",
    fg=WHITE,
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2"
).pack(side="left", ipadx=12, ipady=8, padx=4)

result_label = tk.Label(
    card,
    text="ҚАУІПСІЗДІК ДЕҢГЕЙІ: --",
    font=("Arial", 12, "bold"),
    bg=CARD,
    fg=GRAY
)
result_label.pack(anchor="w", pady=5)

score_label = tk.Label(
    card,
    text="Бағалау: 0/6",
    font=("Arial", 10),
    bg=CARD,
    fg=WHITE
)
score_label.pack(anchor="w")

advice_label = tk.Label(
    card,
    text="Тексеру нәтижесі осы жерде көрсетіледі.",
    font=("Arial", 10),
    bg=CARD,
    fg=GRAY,
    justify="left",
    wraplength=620
)
advice_label.pack(anchor="w", pady=8)


# FILE ANALYSIS CARD

file_card = tk.Frame(
    root,
    bg=CARD,
    padx=25,
    pady=18
)
file_card.pack(fill="x", padx=35, pady=8)

tk.Label(
    file_card,
    text="02  |  FILE EXTENSION ANALYZER",
    font=("Arial", 13, "bold"),
    bg=CARD,
    fg=GREEN
).pack(anchor="w", pady=(0, 12))

file_entry = tk.Entry(
    file_card,
    font=("Arial", 12),
    bg="#25364C",
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat"
)
file_entry.pack(fill="x", ipady=9)

file_entry.insert(0, "document.pdf")

tk.Button(
    file_card,
    text="ФАЙЛДЫ ТАЛДАУ",
    command=analyze_file,
    bg=GREEN,
    fg=BG,
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2"
).pack(anchor="w", pady=12, ipadx=15, ipady=8)

file_result = tk.Label(
    file_card,
    text="Талдау нәтижесі күтілуде...",
    font=("Arial", 10),
    bg=CARD,
    fg=GRAY,
    wraplength=620
)
file_result.pack(anchor="w")


# SECURITY TIPS

tips_card = tk.Frame(
    root,
    bg=CARD,
    padx=25,
    pady=15
)
tips_card.pack(fill="x", padx=35, pady=8)

tk.Label(
    tips_card,
    text="03  |  SECURITY TIPS",
    font=("Arial", 13, "bold"),
    bg=CARD,
    fg=GREEN
).pack(anchor="w", pady=5)

tips = [
    "• Әр аккаунтқа бөлек құпиясөз қолданыңыз.",
    "• Екі факторлы аутентификацияны қосыңыз.",
    "• Күмәнді файлдар мен сілтемелерді ашпаңыз.",
    "• Құпиясөзді ешкімге бермеңіз."
]

for tip in tips:
    tk.Label(
        tips_card,
        text=tip,
        font=("Arial", 10),
        bg=CARD,
        fg=WHITE
    ).pack(anchor="w", pady=2)


# FOOTER

tk.Label(
    root,
    text="CYBERGUARD  |  PYTHON SECURITY PROJECT",
    font=("Arial", 9),
    bg=BG,
    fg=GRAY
).pack(pady=12)

root.mainloop()
