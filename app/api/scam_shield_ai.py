from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.auth.firebase_auth import (
    verify_firebase_token
)

from app.services.scam_service import (
    calculate_scam_risk
)

from app.agents.scam_shield_agent import (
    run_scam_shield_agent
)

from app.services.scam_insight_service import (
    save_scam_insight
)

router = APIRouter(
    tags=["Scam Shield AI"]
)


@router.post("/scam-analysis")
def scam_analysis(
    scam_text: str,
    user_data=Depends(
        verify_firebase_token
    ),
    db: Session = Depends(get_db)
):

    risk_data = (
        calculate_scam_risk(
            scam_text
        )
    )

    ai_response = (
        run_scam_shield_agent(

            scam_text=scam_text,

            risk_score=
                risk_data[
                    "risk_score"
                ],

            risk_level=
                risk_data[
                    "risk_level"
                ],

            red_flags=
                risk_data[
                    "red_flags"
                ]
        )
    )

    save_scam_insight(
        db=db,
        insight_text=str(ai_response)
    )

    return {
        "success": True,
        "message":
            "Scam analysis generated successfully",
        "data": {

            "risk_score":
                risk_data[
                    "risk_score"
                ],

            "risk_level":
                risk_data[
                    "risk_level"
                ],

            "scam_type":
                risk_data[
                    "scam_type"
                ],

            "red_flags":
                risk_data[
                    "red_flags"
                ],

            "scam_analysis":
                ai_response
        }
    }