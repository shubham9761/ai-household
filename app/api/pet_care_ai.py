from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.expense import Expense

from app.auth.firebase_auth import (
    verify_firebase_token
)

from app.services.pet_service import (
    calculate_pet_metrics
)

from app.agents.pet_care_agent import (
    run_pet_care_agent
)

from app.services.pet_insight_service import (
    save_pet_insight
)

router = APIRouter(
    tags=["Pet Care AI"]
)


@router.get("/pet-analysis")
def pet_analysis(
    user_data=Depends(
        verify_firebase_token
    ),
    db: Session = Depends(get_db)
):

    expenses = db.query(
        Expense
    ).all()

    pet_data = (
        calculate_pet_metrics(
            expenses
        )
    )

    if pet_data[
        "total_pet_spending"
    ] == 0:

        return {
            "success": False,
            "message":
                "No pet expenses found",
            "data": None
        }

    ai_response = (
        run_pet_care_agent(

            pet_expenses=
                pet_data[
                    "pet_summary"
                ],

            total_pet_spending=
                pet_data[
                    "total_pet_spending"
                ],

            estimated_savings=
                pet_data[
                    "estimated_savings"
                ]
        )
    )

    save_pet_insight(
        db=db,
        insight_text=str(ai_response)
    )

    return {
        "success": True,
        "message":
            "Pet analysis generated successfully",
        "data": {

            "total_pet_spending":
                pet_data[
                    "total_pet_spending"
                ],

            "highest_expense":
                pet_data[
                    "highest_expense"
                ],

            "highest_amount":
                pet_data[
                    "highest_amount"
                ],

            "estimated_savings":
                pet_data[
                    "estimated_savings"
                ],

            "pet_ai_analysis":
                ai_response
        }
    }