from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.auth.firebase_auth import (
    verify_firebase_token
)

from app.services.financial_health_service import (
    calculate_financial_health
)

router = APIRouter(
    tags=["Financial Health"]
)


@router.get("/financial-health")
def financial_health(

    user_data=Depends(
        verify_firebase_token
    ),

    db: Session = Depends(get_db)

):
    """
    Financial Health Dashboard API
    """

    firebase_uid = user_data["uid"]

    financial_data = calculate_financial_health(

        db=db,

        firebase_uid=firebase_uid

    )

    return {

        "success": True,

        "message": "Financial health calculated successfully",

        "data": financial_data

    }