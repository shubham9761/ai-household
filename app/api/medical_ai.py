from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.expense import Expense

from app.auth.firebase_auth import (
    verify_firebase_token
)

from app.services.medical_service import (
    calculate_medical_metrics
)

from app.agents.medical_bill_agent import (
    run_medical_bill_agent
)

from app.services.medical_insight_service import (
    save_medical_insight
)

router = APIRouter(
    tags=["Medical AI"]
)


@router.get("/medical-analysis")
def medical_analysis(
    user_data=Depends(
        verify_firebase_token
    ),
    db: Session = Depends(get_db)
):

    expenses = db.query(
        Expense
    ).all()

    medical_data = (
        calculate_medical_metrics(
            expenses
        )
    )

    if not medical_data[
        "medical_expenses"
    ]:

        return {
            "success": False,
            "message":
                "No medical expenses found",
            "data": None
        }

    ai_response = (
        run_medical_bill_agent(

            medical_expenses=
                medical_data[
                    "medical_summary"
                ],

            total_medical_spending=
                medical_data[
                    "total_medical_spending"
                ],

            estimated_savings=
                medical_data[
                    "estimated_savings"
                ]
        )
    )

    save_medical_insight(
        db=db,
        insight_text=str(ai_response)
    )

    return {
        "success": True,
        "message":
            "Medical analysis generated successfully",
        "data": {

            "total_medical_spending":
                medical_data[
                    "total_medical_spending"
                ],

            "highest_expense":
                medical_data[
                    "highest_expense"
                ],

            "highest_amount":
                medical_data[
                    "highest_amount"
                ],

            "estimated_savings":
                medical_data[
                    "estimated_savings"
                ],

            "medical_ai_analysis":
                ai_response
        }
    }