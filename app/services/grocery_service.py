from sqlalchemy.orm import Session

from app.models.expense import Expense


GROCERY_CATEGORIES = [
    "Groceries",
    "Food",
    "Supermarket",
    "Kitchen"
]


# ==========================================================
# GROCERY METRICS
# ==========================================================

def calculate_grocery_metrics(expenses):
    """
    Calculates grocery-related business metrics.
    """

    grocery_expenses = []

    total_grocery_spending = 0

    highest_expense = None

    highest_amount = 0

    grocery_summary = ""

    for expense in expenses:

        if expense.category in GROCERY_CATEGORIES:

            grocery_expenses.append(expense)

            total_grocery_spending += expense.amount

            grocery_summary += (
                f"{expense.title} - "
                f"${expense.amount:.2f}\n"
            )

            if expense.amount > highest_amount:

                highest_amount = expense.amount

                highest_expense = expense.title

    estimated_savings = round(
        total_grocery_spending * 0.15,
        2
    )

    return {

        "grocery_expenses": grocery_expenses,

        "grocery_summary": grocery_summary,

        "total_grocery_spending":
            round(total_grocery_spending, 2),

        "highest_expense":
            highest_expense,

        "highest_amount":
            highest_amount,

        "estimated_savings":
            estimated_savings
    }


# ==========================================================
# DASHBOARD PREVIEW
# ==========================================================

def get_grocery_preview(
    db: Session,
    firebase_uid: str
):
    """
    Returns lightweight grocery data for the Dashboard.

    No AI is called here.
    """

    expenses = (

        db.query(Expense)

        .filter(
            Expense.firebase_uid == firebase_uid
        )

        .all()

    )

    metrics = calculate_grocery_metrics(
        expenses
    )

    grocery_score = max(

        0,

        min(

            100,

            int(

                100 -

                (
                    metrics["estimated_savings"]

                    /

                    max(
                        metrics["total_grocery_spending"],
                        1
                    )

                ) * 100

            )

        )

    )

    return {

        "title": "Grocery AI",

        "grocery_score": grocery_score,

        "total_spending":
            metrics[
                "total_grocery_spending"
            ],

        "estimated_savings":
            metrics[
                "estimated_savings"
            ],

        "highest_expense":
            metrics[
                "highest_expense"
            ]
    }