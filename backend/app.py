from flask import Flask, request, jsonify
from flask_cors import CORS
import uuid
import json
import os

app = Flask(__name__)
CORS(app)

DATA_FILE = os.path.join(os.path.dirname(__file__), "expenses.json")
def load_expenses():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_expenses():
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f)

expenses = load_expenses()

@app.route("/")
def home():
    return jsonify({"message": "Expense Tracker API is running"})

@app.route("/expenses", methods=["GET"])
def get_expenses():
    category = request.args.get("category")
    if category:
        return jsonify([e for e in expenses if e["category"] == category])
    return jsonify(expenses)

@app.route("/expenses", methods=["POST"])
def add_expense():
    data = request.get_json()
    expense = {
        "id": str(uuid.uuid4()),
        "amount": float(data["amount"]),
        "category": data["category"],
        "date": data["date"],
        "note": data.get("note", "")
    }
    expenses.append(expense)
    save_expenses()
    return jsonify(expense), 201

@app.route("/expenses/<expense_id>", methods=["DELETE"])
def delete_expense(expense_id):
    global expenses
    expenses = [e for e in expenses if e["id"] != expense_id]
    save_expenses()
    return jsonify({"message": "Deleted"})

@app.route("/summary", methods=["GET"])
def summary():
    total = sum(e["amount"] for e in expenses)
    by_category = {}
    for e in expenses:
        by_category[e["category"]] = by_category.get(e["category"], 0) + e["amount"]
    return jsonify({"total": total, "by_category": by_category})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
    