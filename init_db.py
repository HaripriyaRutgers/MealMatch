import sqlite3

conn = sqlite3.connect("recipes.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE recipes (
    id INTEGER PRIMARY KEY,
    name TEXT,
    diet TEXT,
    cuisine TEXT,
    contains_nuts INTEGER,
    contains_dairy INTEGER,
    calories INTEGER,
    calorie_level TEXT,
    recipe TEXT
)
""")

cursor.executemany("""
INSERT INTO recipes (name, diet, cuisine, contains_nuts, contains_dairy, calories, calorie_level, recipe)
VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", [
("Veg Salad", "veg", "American", 0, 0, 200, "low", "Chop vegetables and toss with dressing."),
("Chicken Curry", "non-veg", "Indian", 0, 1, 600, "high", "Cook chicken with spices and tomato gravy."),
("Pasta", "veg", "Italian", 0, 1, 450, "medium", "Boil pasta and mix with sauce."),
("Peanut Stir Fry", "veg", "Asian", 1, 0, 500, "medium", "Stir fry vegetables with peanut sauce."),
("Grilled Chicken", "non-veg", "American", 0, 0, 400, "medium", "Season and grill chicken."),
("Fruit Bowl", "veg", "Global", 0, 0, 150, "low", "Cut fruits and mix together."),
("Cheese Pizza", "veg", "Italian", 0, 1, 700, "high", "Bake dough with cheese and sauce."),
("Veg Soup", "veg", "Global", 0, 0, 180, "low", "Boil vegetables in broth."),
("Paneer Tikka", "veg", "Indian", 0, 1, 450, "medium", "Marinate paneer and grill."),
("Beef Burger", "non-veg", "American", 0, 1, 800, "high", "Grill beef patty and assemble burger."),

("Sushi", "non-veg", "Japanese", 0, 0, 300, "medium", "Roll rice with fish and seaweed."),
("Falafel Wrap", "veg", "Middle Eastern", 0, 0, 400, "medium", "Wrap falafel with veggies."),
("Pad Thai", "non-veg", "Thai", 1, 0, 550, "medium", "Stir fry noodles with sauce."),
("Tacos", "non-veg", "Mexican", 0, 1, 500, "medium", "Fill tortillas with meat."),
("Omelette", "veg", "Global", 0, 1, 250, "low", "Cook eggs with fillings."),
("Ramen", "non-veg", "Japanese", 0, 0, 650, "high", "Cook noodles in broth."),
("Greek Salad", "veg", "Greek", 0, 1, 220, "low", "Mix vegetables with feta."),
("Butter Chicken", "non-veg", "Indian", 0, 1, 700, "high", "Cook chicken in creamy sauce."),
("Avocado Toast", "veg", "American", 0, 0, 300, "medium", "Spread avocado on toast."),
("Biryani", "non-veg", "Indian", 0, 1, 750, "high", "Cook rice with meat and spices."),

("Veg Fried Rice", "veg", "Chinese", 0, 0, 400, "medium", "Stir fry rice with vegetables."),
("Chicken Fried Rice", "non-veg", "Chinese", 0, 0, 500, "medium", "Stir fry rice with chicken."),
("Spring Rolls", "veg", "Chinese", 0, 0, 300, "medium", "Roll vegetables in wrappers and fry."),
("Nachos", "veg", "Mexican", 0, 1, 600, "high", "Top chips with cheese and bake."),
("Quesadilla", "veg", "Mexican", 0, 1, 450, "medium", "Grill tortilla with cheese filling."),
("Shakshuka", "veg", "Middle Eastern", 0, 0, 350, "medium", "Cook eggs in tomato sauce."),
("Hummus Bowl", "veg", "Middle Eastern", 0, 0, 300, "medium", "Blend chickpeas and serve."),
("Chicken Shawarma", "non-veg", "Middle Eastern", 0, 1, 550, "medium", "Cook spiced chicken and wrap."),
("Fish Tacos", "non-veg", "Mexican", 0, 1, 450, "medium", "Fill tortillas with fish."),
("Lasagna", "veg", "Italian", 0, 1, 700, "high", "Layer pasta with sauce and bake."),

("Mac and Cheese", "veg", "American", 0, 1, 650, "high", "Cook pasta with cheese sauce."),
("Caesar Salad", "non-veg", "American", 0, 1, 350, "medium", "Mix lettuce with dressing and chicken."),
("Tomato Soup", "veg", "Global", 0, 0, 200, "low", "Cook tomatoes and blend."),
("Miso Soup", "veg", "Japanese", 0, 0, 150, "low", "Boil miso paste with tofu."),
("Chicken Nuggets", "non-veg", "American", 0, 1, 500, "medium", "Bread and fry chicken."),
("French Fries", "veg", "American", 0, 0, 400, "medium", "Fry potato strips."),
("Pancakes", "veg", "American", 0, 1, 350, "medium", "Cook batter on pan."),
("Waffles", "veg", "American", 0, 1, 400, "medium", "Cook batter in waffle iron."),
("Chocolate Cake", "veg", "Global", 0, 1, 600, "high", "Bake chocolate batter."),
("Ice Cream", "veg", "Global", 0, 1, 300, "medium", "Freeze sweetened cream."),

("Grilled Salmon", "non-veg", "American", 0, 0, 450, "medium", "Season and grill salmon."),
("Steak", "non-veg", "American", 0, 0, 700, "high", "Cook beef steak on pan."),
("Chicken Salad", "non-veg", "American", 0, 0, 350, "medium", "Mix chicken with veggies."),
("Veg Wrap", "veg", "Global", 0, 0, 300, "medium", "Wrap vegetables in tortilla."),
("Tofu Stir Fry", "veg", "Asian", 0, 0, 350, "medium", "Cook tofu with vegetables."),
("Lentil Soup", "veg", "Indian", 0, 0, 250, "low", "Boil lentils with spices."),
("Chole Bhature", "veg", "Indian", 0, 1, 700, "high", "Cook chickpeas and fry bread."),
("Dosa", "veg", "Indian", 0, 0, 300, "medium", "Cook fermented batter on pan."),
("Idli", "veg", "Indian", 0, 0, 200, "low", "Steam rice cakes."),
("Upma", "veg", "Indian", 0, 0, 250, "low", "Cook semolina with vegetables.")
])

conn.commit()
conn.close()

print("Database initialized!")