from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)

import os

def get_db():
    db_path = os.path.abspath("recipes.db")
    print("USING DB AT:", db_path)  # 🔥 ADD THIS
    return sqlite3.connect(db_path)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No data received"}), 400

    diet = data.get("diet")
    allergy = data.get("allergy")
    calories = data.get("calories")

    print("DATA RECEIVED:", data)  # debug

    query = "SELECT name, calories FROM recipes WHERE 1=1"
    params = []

    if diet:
        query += " AND diet = ?"
        params.append(diet)

    if calories:
        query += " AND calorie_level = ?"
        params.append(calories)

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
        print("SQL ERROR:", e)
        return jsonify({"error": str(e)}), 500

    conn.close()

    return jsonify([{"name": r[0], "calories": r[1]} for r in results])

if __name__ == "__main__":
    print("Starting Flask server...")  # optional debug
    app.run(debug=True)