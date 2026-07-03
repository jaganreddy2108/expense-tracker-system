# from db_helper import fetch_expenses_for_date

# expenses = fetch_expenses_for_date("2024-08-15")  # Replace with a date that exists in your database

# print(expenses)




from db_helper import insert_expenses, fetch_expenses_for_date

expense_date = "2026-06-30"

expenses = [
    {
        "amount": 250,
        "category": "Food",
        "notes": "Lunch"
    },
    {
        "amount": 100,
        "category": "Travel",
        "notes": "Bus Ticket"
    }
]

insert_expenses(expense_date, expenses)

result = fetch_expenses_for_date(expense_date)

print(result)