from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.expense import Expense
from app.models.income import Income


# ==========================================================
# GET ALL TRANSACTIONS
# ==========================================================

def get_all_transactions(
    db: Session,
    firebase_uid: str
):

    # ======================================================
    # FETCH EXPENSES
    # ======================================================

    expenses = (
        db.query(Expense)
        .filter(
            Expense.firebase_uid == firebase_uid
        )
        .all()
    )

    # ======================================================
    # FETCH INCOME
    # ======================================================

    incomes = (
        db.query(Income)
        .filter(
            Income.firebase_uid == firebase_uid
        )
        .all()
    )

    transactions = []

    # ======================================================
    # EXPENSES
    # ======================================================

    for expense in expenses:

        transactions.append({

            "id": expense.id,

            "transaction_type": "expense",

            "firebase_uid": expense.firebase_uid,

            "title": expense.title,

            "amount": expense.amount,

            "category": expense.category,

            "description": expense.description,

            "payment_mode": expense.payment_mode,

            "tags": expense.tags or [],

            "occurred_at": expense.occurred_at,

            "created_at": expense.created_at,

            "attachment": expense.attachment

        })

    # ======================================================
    # INCOME
    # ======================================================

    for income in incomes:

        transactions.append({

            "id": income.id,

            "transaction_type": "income",

            "firebase_uid": income.firebase_uid,

            # Flutter receives one common field
            "title": income.source,

            "amount": income.amount,

            "category": income.category,

            "description": income.description,

            "payment_mode": income.payment_mode,

            "tags": income.tags or [],

            "occurred_at": income.occurred_at,

            "created_at": income.created_at,

            "attachment": income.attachment

        })

    # ======================================================
    # SORT
    # ======================================================

    transactions.sort(

        key=lambda x: (
            x["occurred_at"]
            if x["occurred_at"]
            else x["created_at"]
        ),

        reverse=True

    )

    return transactions