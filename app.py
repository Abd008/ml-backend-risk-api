from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Backend alive"})

@app.route("/predict", methods=["GET", "POST"])
def predict():
    if request.method == "GET":
        return jsonify({
            "message": "Use POST with JSON body {age, income}"
        })

    data = request.get_json()

    age = data.get("age", 0)
    income = data.get("income", 0)

    decision = "LOW RISK" if age >= 25 and income >= 30000 else "HIGH RISK"

    return jsonify({
        "age": age,
        "income": income,
        "decision": decision
    })


if __name__ == "__main__":
    app.run(debug=True)
