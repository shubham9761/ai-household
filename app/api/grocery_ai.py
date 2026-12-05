from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.expense import Expense

from app.auth.firebase_auth import (
    verify_firebase_token
)

from app.services.grocery_service import (
    calculate_grocery_metrics
)

from app.agents.grocery_saving_agent import (
    run_grocery_saving_agent
)

from app.services.grocery_insight_service import (
    save_grocery_insight
)

router = APIRouter(
    tags=["Grocery AI"]
)


@router.get("/grocery-analysis")
def grocery_analysis(
    user_data=Depends(
        verify_firebase_token
    ),
    db: Session = Depends(get_db)
):

    expenses = db.query(
        Expense
    ).all()

    grocery_data = (
        calculate_grocery_metrics(
            expenses
        )
    )

    if not grocery_data[
        "grocery_expenses"
    ]:

        return {
            "success": False,
            "message":
                "No grocery expenses found",
            "data": None
        }

    ai_response = (
        run_grocery_saving_agent(
            grocery_expenses=
                grocery_data[
                    "grocery_summary"
                ],

            total_grocery_spending=
                grocery_data[
                    "total_grocery_spending"
                ],

            estimated_savings=
                grocery_data[
                    "estimated_savings"
                ]
        )
    )

    save_grocery_insight(
        db=db,
        insight_text=str(ai_response)
    )

    return {
        "success": True,
        "message":
            "Grocery analysis generated successfully",
        "data": {
            "total_grocery_spending":
                grocery_data[
                    "total_grocery_spending"
                ],

            "highest_expense":
                grocery_data[
                    "highest_expense"
                ],

            "highest_amount":
                grocery_data[
                    "highest_amount"
                ],

            "estimated_savings":
                grocery_data[
                    "estimated_savings"
                ],

            "grocery_ai_analysis":
                ai_response
        }
    }