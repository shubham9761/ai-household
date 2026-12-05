from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.expense import Expense

from app.auth.firebase_auth import (
    verify_firebase_token
)

from app.services.monthly_report_service import (
    generate_monthly_metrics
)

from app.agents.monthly_report_agent import (
    run_monthly_report_agent
)

router = APIRouter(
    tags=["Reports"]
)


@router.get("/monthly-report")
def monthly_report(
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

    metrics = generate_monthly_metrics(
        expenses
    )

    ai_report = run_monthly_report_agent(

        expense_summary=
            metrics["expense_summary"],

        total_spending=
            metrics["total_spending"],

        highest_category=
            metrics["highest_category"],

        highest_amount=
            metrics["highest_amount"],

        possible_savings=
            metrics["estimated_savings"]
    )

    return {

        "success": True,

        "message":
            "Monthly report generated successfully",

        "data": {

            "total_spending":
                metrics[
                    "total_spending"
                ],

            "highest_spending_category":
                metrics[
                    "highest_category"
                ],

            "highest_category_amount":
                metrics[
                    "highest_amount"
                ],

            "estimated_possible_savings":
                metrics[
                    "estimated_savings"
                ],

            "category_breakdown":
                metrics[
                    "category_breakdown"
                ],

            "monthly_ai_report":
                ai_report
        }
    }