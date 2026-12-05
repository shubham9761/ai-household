from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.auth.firebase_auth import (
    verify_firebase_token
)

from app.services.dashboard_service import (
    get_dashboard_summary
)
from app.schemas.dashboard_schema import (
    DashboardSummaryResponse
)


router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


@router.get(
    "/summary",
    response_model=DashboardSummaryResponse
)
def dashboard_summary(
    user_data=Depends(verify_firebase_token),
    db: Session = Depends(get_db)
):
    """
    Dashboard Summary API

    Returns all data required by the Dashboard screen.
    """

    firebase_uid = user_data["uid"]

    dashboard_data = get_dashboard_summary(
        db=db,
        firebase_uid=firebase_uid
    )

    return {
        "success": True,
        "message": "Dashboard data fetched successfully",
        "data": dashboard_data
    }