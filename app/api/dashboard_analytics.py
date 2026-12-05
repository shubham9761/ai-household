from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.auth.firebase_auth import verify_firebase_token

from app.services.dashboard_analytics_service import (
    get_dashboard_analytics_cards
)

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


@router.get("/analytics-cards")
def get_analytics_cards(
    user_data=Depends(verify_firebase_token),
    db: Session = Depends(get_db)
):
    """
    Dashboard Analytics Cards
    """

    firebase_uid = user_data["uid"]

    cards = get_dashboard_analytics_cards(
        db=db,
        firebase_uid=firebase_uid
    )

    return {
        "success": True,
        "message": "Dashboard analytics fetched successfully",
        "data": cards
    }