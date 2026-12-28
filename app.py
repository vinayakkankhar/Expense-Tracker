
from flask import Flask, render_template, request, redirect, url_for
from main import load_data, save_data
from datetime import datetime

app = Flask(__name__)


@app.route("/")
def home():
    expenses = load_data()

    total_expenses = sum(item["amount"] for item in expenses)

    return render_template(
        "index.html",
        expenses=expenses,
        total_expenses=total_expenses
    )


@app.route("/add", methods=["POST"])
def add():
    expenses = load_data()

    title = request.form.get("title", "").strip()
    amount = request.form.get("amount", "")
    category = request.form.get("category", "").strip()
    date = request.form.get("date", "")

    try:
        amount = float(amount)

        if not title or not category or amount <= 0 or not date:
            return "Please enter valid expense details.", 400

        expense = {
            "title": title,
            "amount": amount,
            "category": category,
            "date": date
        }

        expenses.append(expense)
        save_data(expenses)

        return redirect(url_for("home"))

    except ValueError:
        return "Invalid amount entered.", 400


if __name__ == "__main__":
    app.run(debug=True)
