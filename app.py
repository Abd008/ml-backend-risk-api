from flask import Flask, jsonify, request
import pickle
import numpy as np
import sqlite3

from database import create_table

with open("risk_model.pkl", "rb") as f:
    model = pickle.load(f)


app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Backend alive"})

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    age = data.get("age", 0)
    income = data.get("income", 0)

    features = np.array([[age, income]])
    prediction = model.predict(features)[0]
    decision = "HIGH RISK" if prediction == 1 else "LOW RISK"

    # Save to database
    conn = sqlite3.connect("predictions.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO predictions (age, income, decision) VALUES (?, ?, ?)",
        (age, income, decision)
    )
@app.route("/logs", methods=["GET"])
def logs():
    conn = sqlite3.connect("predictions.db")
    cursor = conn.cursor()

    rows = cursor.execute(
        "SELECT age, income, decision, timestamp FROM predictions ORDER BY id DESC"
    ).fetchall()

    conn.close()

    data = []
    for row in rows:
        data.append({
            "age": row[0],
            "income": row[1],
            "decision": row[2],
            "timestamp": row[3]
        })

    return jsonify(data)

    conn.commit()
    conn.close()

    return jsonify({
        "age": age,
        "income": income,
        "decision": decision
    })



if __name__ == "__main__":
    create_table()
    app.run(debug=True)
