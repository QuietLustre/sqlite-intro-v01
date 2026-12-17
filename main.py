import sqlite3
from pathlib import Path

# Файл базы данных app.db лежит рядом с main.py
folder = Path(__file__).resolve().parent
con = sqlite3.connect(folder / "app.db")

# Шаг 1. Создаем таблицу bikes (если ее еще нет)
con.execute("""
CREATE TABLE IF NOT EXISTS bikes (
    id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    value INTEGER
)
""")

# Шаг 2. Исходные записи: (модель, тип велосипеда, размер рамы в см).
# Данные вымышленные.
data = [
    ("Trail Rider",  "Горный",     48),
    ("Peak Hunter",  "Горный",     52),
    ("Forest Scout", "Горный",     43),
    ("City Flow",    "Городской",  46),
    ("Urban Glide",  "Городской",  41),
    ("Speed Arrow",  "Шоссейный",  54),
    ("Road Falcon",  "Шоссейный",  50),
    ("Mini Cross",   "Детский",    33),
]

# Добавляем записи только в пустую таблицу,
# чтобы при повторном запуске они не дублировались
count = con.execute("SELECT COUNT(*) FROM bikes").fetchone()[0]

if count == 0:
    con.executemany(
        "INSERT INTO bikes (name, category, value) VALUES (?, ?, ?)",
        data
    )
    con.commit()

# Закрываем соединение с базой
con.close()
