import mysql.connector
from contextlib import contextmanager
from logging_setup import setup_logger

logger = setup_logger("db_helper")

@contextmanager
def get_db_cursor(commit=False):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Jaganreddy@21",
        database="expense_manager"
    )

    cursor = connection.cursor(dictionary=True)

    yield cursor

    if commit:
        connection.commit()

    cursor.close()
    connection.close()

def fetch_expenses_for_date(expense_date):
    logger.info(f"Fetching expenses for date: {expense_date}")

    with get_db_cursor() as cursor:
        cursor.execute(
            """
            SELECT amount, category, notes
            FROM expenses
            WHERE expense_date = %s
            """,
            (expense_date,)
        )

        expenses = cursor.fetchall()

    return expenses

def delete_expenses_for_date(expense_date):
    logger.info(f"Deleting expenses for date: {expense_date}")

    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            """
            DELETE FROM expenses
            WHERE expense_date = %s
            """,
            (expense_date,)
        )

def insert_expenses(expense_date, expenses):
    logger.info(f"Inserting expenses for date: {expense_date}")

    with get_db_cursor(commit=True) as cursor:
        for expense in expenses:
            cursor.execute(
                """
                INSERT INTO expenses
                (expense_date, amount, category, notes)
                VALUES (%s, %s, %s, %s)
                """,
                (
                    expense_date,
                    expense["amount"],
                    expense["category"],
                    expense["notes"]
                )
            )

def fetch_expense_summary(start_date, end_date):
    logger.info(f"Fetching expense summary from {start_date} to {end_date}")

    with get_db_cursor() as cursor:
        cursor.execute(
            """
            SELECT
                category,
                SUM(amount) AS total
            FROM expenses
            WHERE expense_date BETWEEN %s AND %s
            GROUP BY category
            """,
            (start_date, end_date)
        )

        summary = cursor.fetchall()

    return summary

def fetch_dashboard_summary():
    with get_db_cursor() as cursor:

        cursor.execute("""
            SELECT
                COALESCE(SUM(amount), 0) AS total_expense,
                COUNT(DISTINCT category) AS category_count
            FROM expenses
        """)

        summary = cursor.fetchone()

        cursor.execute("""
            SELECT
                COALESCE(SUM(amount), 0) AS today_expense
            FROM expenses
            WHERE expense_date = CURDATE()
        """)

        today = cursor.fetchone()

        cursor.execute("""
            SELECT category,
                   SUM(amount) AS total
            FROM expenses
            GROUP BY category
            ORDER BY total DESC
            LIMIT 1
        """)

        top = cursor.fetchone()

        return {
            "total_expense": summary["total_expense"],
            "today_expense": today["today_expense"],
            "category_count": summary["category_count"],
            "top_category": top["category"] if top else "-"
        }
    
def fetch_category_distribution():
    with get_db_cursor() as cursor:

        cursor.execute("""
            SELECT
                category,
                SUM(amount) AS total
            FROM expenses
            GROUP BY category
            ORDER BY total DESC
        """)

        return cursor.fetchall()
    
def fetch_monthly_expense_trend():
    with get_db_cursor() as cursor:

        cursor.execute("""
            SELECT
                DATE_FORMAT(expense_date, '%Y-%m') AS month,
                SUM(amount) AS total
            FROM expenses
            GROUP BY DATE_FORMAT(expense_date, '%Y-%m')
            ORDER BY month
        """)

        return cursor.fetchall()
    
def fetch_recent_expenses(limit=5):
    with get_db_cursor() as cursor:

        cursor.execute("""
            SELECT
                expense_date,
                category,
                amount,
                notes
            FROM expenses
            ORDER BY expense_date DESC, id DESC
            LIMIT %s
        """, (limit,))

        return cursor.fetchall()
    
def fetch_budget(month):
    with get_db_cursor() as cursor:

        cursor.execute("""
            SELECT amount
            FROM budget
            WHERE month = %s
        """, (month,))

        result = cursor.fetchone()

        if result:
            return result["amount"]

        return 0
    
def save_budget(month, amount):
    with get_db_cursor(commit=True) as cursor:

        cursor.execute("""
            INSERT INTO budget(month, amount)
            VALUES(%s, %s)
            ON DUPLICATE KEY UPDATE
                amount = VALUES(amount)
        """, (month, amount))