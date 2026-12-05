from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.expense import Expense

from app.auth.firebase_auth import (
    verify_firebase_token
)

from app.agents.financial_coach_agent import (
    run_financial_coach_agent
)

router = APIRouter(
    tags=["Financial AI"]
)


@router.get("/financial-coach")
def financial_coach(
    user_data=Depends(
        verify_firebase_token
    ),
    db: Session = Depends(get_db)
):

    expenses = db.query(
        Expense
    ).all()

    if not expenses:

        return {
            "success": False,
            "message": "No expenses found",
            "data": None
        }

    total_amount = 0

    category_totals = {}

    expense_text = ""

    for expense in expenses:

        total_amount += expense.amount

        category = expense.category or "Other"

        if category not in category_totals:
            category_totals[category] = 0

        category_totals[category] += expense.amount

        expense_text += (
            f"{expense.title} - "
            f"${expense.amount} - "
            f"{category}\n"
        )

    highest_category = max(
        category_totals,
        key=category_totals.get
    )

    highest_category_amount = (
        category_totals[
            highest_category
        ]
    )

    suggested_savings = round(
        total_amount * 0.15,
        2
    )

    ai_response = (
        run_financial_coach_agent(
            expense_text=expense_text,
            total_amount=total_amount,
            highest_category=highest_category,
            suggested_savings=suggested_savings
        )
    )

    return {
        "success": True,
        "message":
            "Financial coaching generated successfully",
        "data": {

            "total_spending":
                total_amount,

            "highest_spending_category":
                highest_category,

            "highest_category_amount":
                highest_category_amount,

            "suggested_monthly_savings_goal":
                suggested_savings,

            "category_breakdown":
                category_totals,

            "ai_financial_coaching":
                ai_response
        }
    }