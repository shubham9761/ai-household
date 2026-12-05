from collections import defaultdict

from sqlalchemy.orm import Session

from app.models.expense import Expense


# ==========================================================
# MONTHLY METRICS
# ==========================================================

def generate_monthly_metrics(expenses):
    """
    Generates all business metrics required for the
    Monthly Report and Dashboard Preview.
    """

    total_spending = 0.0

    category_totals = defaultdict(float)

    expense_summary = ""

    transaction_count = 0

    for expense in expenses:

        transaction_count += 1

        total_spending += expense.amount

        category = expense.category or "Other"

        category_totals[category] += expense.amount

        expense_summary += (
            f"{expense.title} - "
            f"${expense.amount:.2f} - "
            f"{category}\n"
        )

    if category_totals:

        highest_category = max(
            category_totals,
            key=category_totals.get
        )

        highest_amount = category_totals[
            highest_category
        ]

    else:

        highest_category = None

        highest_amount = 0

    estimated_savings = round(
        total_spending * 0.10,
        2
    )

    return {

        "expense_summary": expense_summary,

        "transaction_count": transaction_count,

        "total_spending": round(
            total_spending,
            2
        ),

        "category_breakdown": dict(
            category_totals
        ),

        "highest_category": highest_category,

        "highest_amount": highest_amount,

        "estimated_savings": estimated_savings
    }


# ==========================================================
# MONTHLY DASHBOARD PREVIEW
# ==========================================================

def get_monthly_preview(
    db: Session,
    firebase_uid: str
):
    """
    Dashboard preview.

    No AI call.
    """

    expenses = (

        db.query(
            Expense
        )

        .filter(
            Expense.firebase_uid == firebase_uid
        )

        .all()

    )

    metrics = generate_monthly_metrics(
        expenses
    )

    budget_score = max(

        0,

        min(

            100,

            int(

                100 -

                (
                    metrics["estimated_savings"]

                    /

                    max(
                        metrics["total_spending"],
                        1
                    )

                ) * 100

            )

        )

    )

    return {

        "title": "Monthly Analytics",

        "month": None,

        "budget_score": budget_score,

        "net_savings":
            metrics[
                "estimated_savings"
            ],

        "total_spending":
            metrics[
                "total_spending"
            ],

        "transaction_count":
            metrics[
                "transaction_count"
            ]
    }