from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.expense import Expense

from app.auth.firebase_auth import (
    verify_firebase_token
)

from app.agents.expense_analysis_agent import (
    run_expense_analysis_agent
)

from app.services.ai_memory_service import (
    save_ai_insight,
    get_recent_ai_insights
)

router = APIRouter(
    tags=["Expense AI"]
)


@router.get("/analyze-expenses")
def analyze_expenses(
    user_data=Depends(
        verify_firebase_token
    ),
    db: Session = Depends(get_db)
):

    firebase_uid = user_data["uid"]

    # =====================================
    # LOAD USER EXPENSES
    # =====================================

    expenses = (
        db.query(Expense)
        .filter(
            Expense.firebase_uid == firebase_uid
        )
        .all()
    )

    if not expenses:

        return {
            "success": False,
            "message": "No expenses found",
            "data": None
        }

    # =====================================
    # CALCULATE STATISTICS
    # =====================================

    expense_text = ""

    total_amount = 0

    high_expense_count = 0

    food_expenses = 0

    entertainment_expenses = 0

    shopping_expenses = 0

    for expense in expenses:

        expense_text += (
            f"{expense.title} - "
            f"${expense.amount} - "
            f"{expense.category}\n"
        )

        total_amount += expense.amount

        if expense.amount >= 100:
            high_expense_count += 1

        if expense.category:

            category = expense.category.lower()

            if category == "food":
                food_expenses += 1

            elif category == "entertainment":
                entertainment_expenses += 1

            elif category == "shopping":
                shopping_expenses += 1

    # =====================================
    # FINANCIAL SCORE
    # =====================================

    financial_score = 10

    if high_expense_count >= 3:
        financial_score -= 2

    if shopping_expenses >= 3:
        financial_score -= 2

    if entertainment_expenses >= 3:
        financial_score -= 1

    if total_amount >= 1000:
        financial_score -= 2

    if financial_score < 1:
        financial_score = 1

    # =====================================
    # AI MEMORY
    # =====================================

    previous_insights = get_recent_ai_insights(
        db=db,
        firebase_uid=firebase_uid,
        limit=3
    )

    memory_context = ""

    for insight in previous_insights:

        memory_context += (
            f"- {insight.insight_text}\n"
        )

    # =====================================
    # AI ANALYSIS
    # =====================================

    ai_response = run_expense_analysis_agent(
        expense_text=expense_text,
        total_amount=total_amount,
        financial_score=financial_score,
        memory_context=memory_context
    )

    # =====================================
    # SAVE AI MEMORY
    # =====================================

    save_ai_insight(
        db=db,
        firebase_uid=firebase_uid,
        insight_type="expense_analysis",
        insight_text=str(ai_response)
    )

    # =====================================
    # RESPONSE
    # =====================================

    return {
        "success": True,
        "message": "Expense analysis generated successfully",
        "data": {

            "total_expenses": len(expenses),

            "total_amount": total_amount,

            "financial_health_score": financial_score,

            "high_expense_transactions": high_expense_count,

            "shopping_expenses": shopping_expenses,

            "entertainment_expenses": entertainment_expenses,

            "food_expenses": food_expenses,

            "memory_used": len(previous_insights),

            "ai_analysis": ai_response

        }
    }