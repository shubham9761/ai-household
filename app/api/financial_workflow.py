from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.expense import Expense
from app.models.ai_insight import AIInsight

from app.workflows.financial_workflow import (
    run_financial_workflow
)

router = APIRouter()


@router.get("/financial-workflow")
def financial_workflow(
    db: Session = Depends(get_db)
):

    expenses = db.query(Expense).all()

    insights = db.query(AIInsight).all()

    if not expenses:

        return {
            "message": "No expenses found"
        }

    expense_text = ""

    for expense in expenses:

        expense_text += (
            f"{expense.title} - "
            f"${expense.amount} - "
            f"{expense.category}\n"
        )

    insight_history = ""

    for insight in insights:

        insight_history += (
            f"{insight.insight_type}: "
            f"{insight.insight_text}\n\n"
        )

    workflow_result = run_financial_workflow(
        expense_text=expense_text,
        insight_history=insight_history
    )

    return workflow_result