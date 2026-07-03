from fastapi import FastAPI, HTTPException
from datetime import date
from typing import List

import db_helper

from pydantic import BaseModel

app = FastAPI()

class Expense(BaseModel):
    amount: float
    category: str
    notes: str

class DateRange(BaseModel):
    start_date: date
    end_date: date

class Budget(BaseModel):
    month: str
    amount: float

@app.get("/expenses/{expense_date}", response_model=List[Expense])
def get_expenses(expense_date: date):
    expenses = db_helper.fetch_expenses_for_date(expense_date)

    return expenses

@app.post("/expenses/{expense_date}")
def add_or_update_expenses(expense_date: date, expenses: List[Expense]):
    db_helper.delete_expenses_for_date(expense_date)
    db_helper.insert_expenses(
        expense_date,
        [expense.model_dump() for expense in expenses]
    )

    return {
        "message": "Expenses updated successfully."
    }

@app.post("/analytics")
def get_analytics(date_range: DateRange):
    summary = db_helper.fetch_expense_summary(
        date_range.start_date,
        date_range.end_date
    )

    return summary

@app.get("/dashboard")
def get_dashboard():

    summary = db_helper.fetch_dashboard_summary()

    category_distribution = db_helper.fetch_category_distribution()

    monthly_trend = db_helper.fetch_monthly_expense_trend()

    recent_expenses = db_helper.fetch_recent_expenses()

    return {
        "summary": summary,
        "category_distribution": category_distribution,
        "monthly_trend": monthly_trend,
        "recent_expenses": recent_expenses
    }   

@app.get("/budget/{month}")
def get_budget(month: str):

    amount = db_helper.fetch_budget(month)

    return {
        "month": month,
        "amount": amount
    }

@app.post("/budget")
def save_budget(budget: Budget):

    db_helper.save_budget(
        budget.month,
        budget.amount
    )

    return {
        "message": "Budget saved successfully."
    }