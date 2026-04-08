from flask import Flask, request, jsonify, render_template
import sqlite3
import os

app = Flask(__name__)

def init_analytics():
    conn = sqlite3.connect("recipes.db")
    conn.execute("""CREATE TABLE IF NOT EXISTS analytics (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        event_type TEXT,
        value TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )""")
    conn.commit()
    conn.close()

init_analytics()

def get_db():
    db_path = os.path.abspath("recipes.db")
    return sqlite3.connect(db_path)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data received"}), 400

    diet    = data.get("diet")
    allergy = data.get("allergy")
    calories = data.get("calories")
    cuisine = data.get("cuisine")

    query = "SELECT name, cuisine, recipe, calories FROM recipes WHERE 1=1"
    params = []

    if diet == "veg":
        query += " AND diet = ?"
        params.append("veg")
    elif diet == "non-veg":
        query += " AND (diet = ? OR diet = ?)"
        params.append("non-veg")
        params.append("veg")

    if calories:
        query += " AND calorie_level = ?"
        params.append(calories)

    if cuisine:
        query += " AND cuisine = ?"
        params.append(cuisine)

    if allergy == "nuts":
        query += " AND contains_nuts = 0"
    elif allergy == "dairy":
        query += " AND contains_dairy = 0"

    query += " LIMIT 5"

    conn = sqlite3.connect("recipes.db")
    cursor = conn.cursor()

    try:
        cursor.execute(query, params)
        results = cursor.fetchall()
    except Exception as e:
        conn.close()
        return jsonify({"error": str(e)}), 500

    # Track analytics
    try:
        for key, val in [("diet", diet), ("cuisine", cuisine), ("calories", calories), ("allergy", allergy)]:
            if val:
                cursor.execute("INSERT INTO analytics (event_type, value) VALUES (?, ?)", (f"filter_{key}", val))
        for r in results:
            cursor.execute("INSERT INTO analytics (event_type, value) VALUES (?, ?)", ("meal_recommended", r[0]))
        conn.commit()
    except Exception:
        pass

    conn.close()
    return jsonify([{"name": r[0], "cuisine": r[1], "recipe": r[2], "calories": r[3]} for r in results])

@app.route("/analytics")
def analytics():
    conn = sqlite3.connect("recipes.db")
    cursor = conn.cursor()

    cursor.execute("""SELECT value, COUNT(*) as cnt FROM analytics
                      WHERE event_type='meal_recommended'
                      GROUP BY value ORDER BY cnt DESC LIMIT 5""")
    top_meals = [{"name": r[0], "count": r[1]} for r in cursor.fetchall()]

    cursor.execute("""SELECT value, COUNT(*) as cnt FROM analytics
                      WHERE event_type='filter_cuisine'
                      GROUP BY value ORDER BY cnt DESC LIMIT 5""")
    top_cuisines = [{"name": r[0], "count": r[1]} for r in cursor.fetchall()]

    cursor.execute("""SELECT event_type, value, COUNT(*) as cnt FROM analytics
                      WHERE event_type IN ('filter_diet','filter_allergy','filter_calories')
                      GROUP BY event_type, value ORDER BY cnt DESC LIMIT 8""")
    top_filters = [{"type": r[0].replace("filter_", ""), "value": r[1], "count": r[2]}
                   for r in cursor.fetchall()]

    cursor.execute("SELECT COUNT(DISTINCT id) FROM analytics WHERE event_type='meal_recommended'")
    total_searches = cursor.fetchone()[0] or 0

    conn.close()
    return jsonify({
        "top_meals": top_meals,
        "top_cuisines": top_cuisines,
        "top_filters": top_filters,
        "total_searches": total_searches
    })

if __name__ == "__main__":
    print("Starting Flask server...")
    app.run(debug=True)
