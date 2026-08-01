from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import json
import os

app = FastAPI(
    title="Smart Expense Tracker API",
    description="A REST API to manage personal expenses",
    version="1.0.0"
)

DATA_FILE = os.path.join(os.path.dirname(__file__), "expenses.json")


class Expense(BaseModel):
    id: int
    title: str
    amount: float
    category: str
    date: str


def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_expenses(expenses):
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)


@app.get("/")
def home():
    return {
        "message": "Welcome to Smart Expense Tracker API",
        "docs": "/docs"
    }


@app.post("/expenses")
def add_expense(expense: Expense):
    expenses = load_expenses()

    for item in expenses:
        if item["id"] == expense.id:
            raise HTTPException(status_code=400, detail="Expense ID already exists")

    expenses.append(expense.model_dump())
    save_expenses(expenses)

    return {
        "message": "Expense added successfully",
        "expense": expense
    }
    
@app.get("/expenses")
def get_expenses():
    return load_expenses()


@app.get("/expenses/category/{category}")
def get_expenses_by_category(category: str):
    expenses = load_expenses()
    filtered = [
        expense for expense in expenses
        if expense["category"].lower() == category.lower()
    ]
    return filtered


@app.get("/expenses/total")
def get_total_expenses():
    expenses = load_expenses()

    overall_total = sum(expense["amount"] for expense in expenses)

    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        category_totals[category] = (
            category_totals.get(category, 0) + expense["amount"]
        )

    return {
        "overall_total": overall_total,
        "category_totals": category_totals
    }


@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    expenses = load_expenses()

    updated = [expense for expense in expenses if expense["id"] != expense_id]

    if len(updated) == len(expenses):
        raise HTTPException(status_code=404, detail="Expense not found")

    save_expenses(updated)

    return {"message": "Expense deleted successfully"}


# BONUS: Monthly Summary
@app.get("/summary/monthly")
def monthly_summary(month: str):
    expenses = load_expenses()

    monthly = [
        expense for expense in expenses
        if expense["date"].startswith(month)
    ]

    total = sum(expense["amount"] for expense in monthly)

    return {
        "month": month,
        "total": total,
        "expenses": monthly
    }