from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.auth.firebase_auth import (
    verify_firebase_token
)

from app.services.transaction_service import (
    get_all_transactions
)

router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)


@router.get("/")
def get_transactions(
    user=Depends(verify_firebase_token),
    db: Session = Depends(get_db)
):
    """
    Get all transactions (Expense + Income)
    merged into one timeline.
    """

    firebase_uid = user["uid"]

    transactions = get_all_transactions(
        db=db,
        firebase_uid=firebase_uid
    )

    return {
        "success": True,
        "message": "Transactions fetched successfully.",
        "data": transactions
    }