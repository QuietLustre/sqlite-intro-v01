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

# Шаг 3. Все записи
print("Все записи")
rows = con.execute("SELECT * FROM bikes ORDER BY id").fetchall()
for row in rows:
    print(row)

# Шаг 4. Записи одной категории
chosen_category = "Горный"
print("\nВыбранная категория:", chosen_category)
rows = con.execute(
    "SELECT * FROM bikes WHERE category = ?",
    (chosen_category,)
).fetchall()
for row in rows:
    print(row)

# Шаг 5. Фильтр по числу: размер рамы строго больше 45 см
limit = 45
print("\nФильтр: размер рамы больше", limit, "см")
rows = con.execute(
    "SELECT * FROM bikes WHERE value > ?",
    (limit,)
).fetchall()
for row in rows:
    print(row)

# Шаг 6. Сортировка по размеру рамы по возрастанию
print("\nСортировка по value (ASC)")
rows = con.execute(
    "SELECT * FROM bikes ORDER BY value ASC, id ASC"
).fetchall()
for row in rows:
    print(row)

# Шаг 7. Изменяем размер рамы у записи с id = 3
# (на велосипед поставили раму другого размера)
record_id = 3
new_value = 46

con.execute(
    "UPDATE bikes SET value = ? WHERE id = ?",
    (new_value, record_id)
)
con.commit()

print("\nПосле изменения:")
print(con.execute(
    "SELECT * FROM bikes WHERE id = ?",
    (record_id,)
).fetchone())

# Шаг 8. Удаляем другую запись - с id = 5
record_id = 5
con.execute(
    "DELETE FROM bikes WHERE id = ?",
    (record_id,)
)
con.commit()

print("\nПосле удаления:")
for row in con.execute("SELECT * FROM bikes ORDER BY id"):
    print(row)

# Закрываем соединение с базой
con.close()
