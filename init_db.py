import sqlite3

conn = sqlite3.connect("recipes.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE recipes (
    id INTEGER PRIMARY KEY,
    name TEXT,
    diet TEXT,
    contains_nuts INTEGER,
    contains_dairy INTEGER,
    calories INTEGER,
    calorie_level TEXT
)
""")

cursor.executemany("""
INSERT INTO recipes (name, diet, contains_nuts, contains_dairy, calories, calorie_level)
VALUES (?, ?, ?, ?, ?, ?)
""", [
    ("Veg Salad", "veg", 0, 0, 200, "low"),
    ("Chicken Curry", "non-veg", 0, 1, 600, "high"),
    ("Pasta", "veg", 0, 1, 450, "medium"),
    ("Peanut Stir Fry", "veg", 1, 0, 500, "medium"),
    ("Grilled Chicken", "non-veg", 0, 0, 400, "medium"),
    ("Fruit Bowl", "veg", 0, 0, 150, "low"),
    ("Cheese Pizza", "veg", 0, 1, 700, "high"),
    ("Veg Soup", "veg", 0, 0, 180, "low")
])

conn.commit()
conn.close()

print("Database initialized!")