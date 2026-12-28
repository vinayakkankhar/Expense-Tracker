
from flask import Flask, render_template, request, redirect, url_for
from main import load_data, save_data, load_income, save_income
from datetime import datetime

app = Flask(__name__)


@app.route("/")
def home():
    expenses = load_data()
    income = load_income()

    total_expenses = sum(item["amount"] for item in expenses)
    total_income = sum(item["amount"] for item in income)

    balance = total_income - total_expenses

    return render_template(
        "index.html",
        expenses=expenses,
        income=income,
        total_expenses=total_expenses,
        total_income=total_income,
        balance=balance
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


@app.route("/add_income", methods=["POST"])
def add_income():
    income = load_income()

    amount = request.form.get("amount", "")

    try:
        amount = float(amount)

        if amount <= 0:
            return "Please enter a valid income amount.", 400

        record = {
            "amount": amount,
            "date": datetime.now().strftime("%d-%m-%Y")
        }

        income.append(record)
        save_income(income)

        return redirect(url_for("home"))

    except ValueError:
        return "Invalid income amount.", 400
@app.route("/clear_expenses", methods=["POST"])
def clear_expenses():
    save_data([])
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
