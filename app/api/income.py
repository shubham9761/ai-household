from datetime import datetime

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.income import Income

from app.schemas.income_schema import (
    IncomeCreate,
    IncomeUpdate
)

from app.services.income_service import (
    get_income_by_id,
    delete_income
)

from app.auth.firebase_auth import (
    verify_firebase_token
)

router = APIRouter(
    tags=["Income"]
)


# ==========================================
# RESPONSE BUILDER
# ==========================================

def build_income_response(income: Income) -> dict:
    """
    Build a standardized income response.
    """

    return {
        "id": income.id,
        "firebase_uid": income.firebase_uid,
        "source": income.source,
        "amount": float(income.amount),
        "frequency": income.frequency,
        "description": income.description,
        "category": income.category,
        "payment_mode": income.payment_mode,
        "tags": income.tags,
        "occurred_at": income.occurred_at,
        "attachment": income.attachment,
        "created_at": income.created_at
    }


# ==========================================
# CREATE INCOME
# ==========================================

@router.post("/income")
def create_income(
    income: IncomeCreate,
    user_data=Depends(verify_firebase_token),
    db: Session = Depends(get_db)
):
    """
    Create a new income record.
    """

    new_income = Income(
        firebase_uid=user_data["uid"],
        source=income.source,
        amount=income.amount,
        frequency=income.frequency,
        description=income.description,
        category=income.category,
        payment_mode=income.payment_mode,
        tags=income.tags,
        occurred_at=income.occurred_at,
        attachment=income.attachment
    )

    db.add(new_income)
    db.commit()
    db.refresh(new_income)

    return {
        "success": True,
        "message": "Income added successfully",
        "data": build_income_response(new_income)
    }


# ==========================================
# GET ALL INCOME
# ==========================================

@router.get("/income")
def get_income(
    category: str | None = None,
    payment_mode: str | None = None,
    start_date: datetime | None = None,
    end_date: datetime | None = None,
    user_data=Depends(verify_firebase_token),
    db: Session = Depends(get_db)
):
    """
    Return all income records of the authenticated user.
    """

    query = db.query(Income).filter(
        Income.firebase_uid == user_data["uid"]
    )

    if category:
        query = query.filter(
            Income.category == category
        )

    if payment_mode:
        query = query.filter(
            Income.payment_mode == payment_mode
        )

    if start_date:
        query = query.filter(
            Income.occurred_at >= start_date
        )

    if end_date:
        query = query.filter(
            Income.occurred_at <= end_date
        )

    income_list = (
        query
        .order_by(Income.occurred_at.desc())
        .all()
    )

    return {
        "success": True,
        "message": "Income fetched successfully",
        "data": [
            build_income_response(item)
            for item in income_list
        ]
    }


# ==========================================
# UPDATE INCOME
# ==========================================

@router.put("/income/{income_id}")
def update_income(
    income_id: int,
    income_data: IncomeUpdate,
    user_data=Depends(verify_firebase_token),
    db: Session = Depends(get_db)
):
    """
    Update an income record.
    """

    income = get_income_by_id(
        db=db,
        income_id=income_id,
        firebase_uid=user_data["uid"]
    )

    if not income:
        raise HTTPException(
            status_code=404,
            detail="Income not found"
        )

    update_data = income_data.model_dump(
        exclude_unset=True
    )

    for field, value in update_data.items():
        setattr(income, field, value)

    db.commit()
    db.refresh(income)

    return {
        "success": True,
        "message": "Income updated successfully",
        "data": build_income_response(income)
    }


# ==========================================
# DELETE INCOME
# ==========================================

@router.delete("/income/{income_id}")
def remove_income(
    income_id: int,
    user_data=Depends(verify_firebase_token),
    db: Session = Depends(get_db)
):
    """
    Delete an income record.
    """

    income = get_income_by_id(
        db=db,
        income_id=income_id,
        firebase_uid=user_data["uid"]
    )

    if not income:
        raise HTTPException(
            status_code=404,
            detail="Income not found"
        )

    delete_income(
        db=db,
        income=income
    )

    return {
        "success": True,
        "message": "Income deleted successfully"
    }