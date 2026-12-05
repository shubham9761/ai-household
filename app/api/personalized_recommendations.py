from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.expense import Expense
from app.models.ai_insight import AIInsight

from app.agents.personalized_recommendation_agent import (
    run_personalized_recommendation_agent
)
from app.services.conversation_service import (
    save_conversation
)

router = APIRouter()


@router.get("/personalized-recommendations")

def personalized_recommendations(
    db: Session = Depends(get_db)
):

    # Fetch expenses
    expenses = db.query(Expense).all()

    # Fetch previous AI insights
    insights = db.query(AIInsight).all()

    if not expenses:

        return {
            "message": "No expenses found"
        }

    current_expenses = ""

    for expense in expenses:

        current_expenses += (
            f"{expense.title} - "
            f"${expense.amount} - "
            f"{expense.category}\n"
        )

    previous_insights = ""

    for insight in insights:

        previous_insights += (
            f"{insight.insight_type}: "
            f"{insight.insight_text}\n\n"
        )

    # Run AI personalization agent
    ai_response = run_personalized_recommendation_agent(
        current_expenses=current_expenses,
        previous_insights=previous_insights
    )
    save_conversation(
    db=db,
    user_message=current_expenses,
    ai_response=str(ai_response)
    )

    return {
        "total_expenses": len(expenses),
        "total_previous_insights": len(insights),
        "personalized_ai_recommendations": ai_response
    }