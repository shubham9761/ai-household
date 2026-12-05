from sqlalchemy.orm import Session
from sqlalchemy import func, text

from app.models.expense import Expense


# ==========================================================
# CRUD FUNCTIONS
# ==========================================================

def get_all_expenses(
    db: Session,
    firebase_uid: str
):
    """
    Return all expenses for the authenticated user.
    """

    return (
        db.query(Expense)
        .filter(
            Expense.firebase_uid == firebase_uid
        )
        .order_by(
    func.coalesce(
        Expense.occurred_at,
        Expense.created_at
    ).desc()
)
        .all()
    )


def get_expense_by_id(
    db: Session,
    expense_id: int,
    firebase_uid: str
):
    """
    Return a single expense belonging to the authenticated user.
    """

    return (
        db.query(Expense)
        .filter(
            Expense.id == expense_id,
            Expense.firebase_uid == firebase_uid
        )
        .first()
    )


def delete_expense(
    db: Session,
    expense: Expense
):
    """
    Delete an expense.
    """

    db.delete(expense)
    db.commit()


# ==========================================================
# DASHBOARD ANALYTICS
# ==========================================================

def get_total_expenses(
    db: Session,
    firebase_uid: str
):
    """
    Return the lifetime total expenses.
    """

    total = (
        db.query(
            func.coalesce(
                func.sum(Expense.amount),
                0
            )
        )
        .filter(
            Expense.firebase_uid == firebase_uid
        )
        .scalar()
    )

    return float(total)


def get_expense_summary(
    db: Session,
    firebase_uid: str
):
    """
    Dashboard expense analytics.

    Returns:

    - Lifetime Expenses
    - Current Month Expenses
    - Previous Month Expenses
    - Difference
    - Percentage Change
    - Trend
    """

    # ======================================================
    # Lifetime Expense
    # ======================================================

    lifetime_expense = get_total_expenses(
        db=db,
        firebase_uid=firebase_uid
    )

    # ======================================================
    # Current Month Expense
    # ======================================================

    current_month = (
        db.query(
            func.coalesce(
                func.sum(
                    Expense.amount
                ),
                0
            )
        )
        .filter(
            Expense.firebase_uid == firebase_uid,

            func.date_trunc(
                "month",
                Expense.created_at
            )
            ==
            func.date_trunc(
                "month",
                func.now()
            )
        )
        .scalar()
    )

    current_month = float(current_month)

    # ======================================================
    # Previous Month Expense
    # ======================================================

    previous_month = (
        db.query(
            func.coalesce(
                func.sum(
                    Expense.amount
                ),
                0
            )
        )
        .filter(
            Expense.firebase_uid == firebase_uid,

            func.date_trunc(
                "month",
                Expense.created_at
            )
            ==
            func.date_trunc(
                "month",
                func.now() -
                text("INTERVAL '1 month'")
            )
        )
        .scalar()
    )

    previous_month = float(previous_month)

    # ======================================================
    # Difference
    # ======================================================

    difference = round(
        current_month - previous_month,
        2
    )

    # ======================================================
    # Trend
    # ======================================================

    if previous_month == 0:

        change_percentage = None

        if current_month > 0:

            trend = "NEW"

        else:

            trend = "FLAT"

    else:

        change_percentage = round(

            (
                difference /
                previous_month
            ) * 100,

            2

        )

        if difference > 0:

            trend = "UP"

        elif difference < 0:

            trend = "DOWN"

        else:

            trend = "FLAT"

    return {

        "total": lifetime_expense,

        "current_month": current_month,

        "previous_month": previous_month,

        "difference": difference,

        "change_percentage": change_percentage,

        "trend": trend

    }


def get_category_breakdown(
    db: Session,
    firebase_uid: str
):
    """
    Return spending grouped by category.
    """

    results = (

        db.query(

            Expense.category,

            func.sum(
                Expense.amount
            )

        )

        .filter(

            Expense.firebase_uid == firebase_uid

        )

        .group_by(

            Expense.category

        )

        .all()

    )

    total_expense = sum(

        float(amount or 0)

        for _, amount in results

    )

    breakdown = []

    for category, amount in results:

        amount = float(amount or 0)

        percentage = (

            round(

                (
                    amount /
                    total_expense
                ) * 100,

                2

            )

            if total_expense > 0

            else 0

        )

        breakdown.append(

            {

                "category": category or "Other",

                "amount": amount,

                "percentage": percentage,

                "color_key": (
                    category or "Other"
                ).lower()

            }

        )

    breakdown.sort(

        key=lambda x: x["amount"],

        reverse=True

    )

    return breakdown


def get_recent_transactions(
    db: Session,
    firebase_uid: str,
    limit: int = 5
):
    """
    Return latest transactions for dashboard.
    """

    expenses = (

        db.query(Expense)

        .filter(

            Expense.firebase_uid == firebase_uid

        )

        .order_by(
    func.coalesce(
        Expense.occurred_at,
        Expense.created_at
    ).desc()
)

        .limit(limit)

        .all()

    )

    transactions = []

    for expense in expenses:

        transactions.append(

            {

                "title": expense.title,

                "amount": float(expense.amount),

                "category": expense.category,

                "date": expense.created_at,

                "transaction_type": "EXPENSE",

                "status": "COMPLETED"

            }

        )

    return transactions