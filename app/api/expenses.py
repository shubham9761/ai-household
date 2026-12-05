from datetime import datetime

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.expense import Expense

from app.schemas.expense_schema import (
    ExpenseCreate,
    ExpenseUpdate
)

from app.services.ai_service import (
    categorize_expense
)

from app.services.expense_service import (
    get_expense_by_id,
    delete_expense
)

from app.auth.firebase_auth import (
    verify_firebase_token
)

router = APIRouter(
    tags=["Expenses"]
)


# ==========================================
# RESPONSE BUILDER
# ==========================================

def build_expense_response(expense: Expense) -> dict:
    """
    Build a standardized expense response.

    Keeps all API responses consistent.
    """
    return {
        "id": expense.id,
        "firebase_uid": expense.firebase_uid,
        "title": expense.title,
        "amount": float(expense.amount),
        "category": expense.category,
        "description": expense.description,
        "payment_mode": expense.payment_mode,
        "tags": expense.tags,
        "occurred_at": expense.occurred_at,
        "attachment": expense.attachment,
        "created_at": expense.created_at,
    }


# ==========================================
# CREATE EXPENSE
# ==========================================

@router.post("/expenses")
def create_expense(
    expense: ExpenseCreate,
    user_data=Depends(verify_firebase_token),
    db: Session = Depends(get_db)
):
    """
    Create a new expense.
    """

    category = expense.category

    if not category:
        category = categorize_expense(
            expense.title,
            expense.description
        )

    new_expense = Expense(
        firebase_uid=user_data["uid"],
        title=expense.title,
        amount=expense.amount,
        category=category,
        description=expense.description,
        payment_mode=expense.payment_mode,
        tags=expense.tags,
        occurred_at=expense.occurred_at,
        attachment=expense.attachment
    )

    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return {
        "success": True,
        "message": "Expense added successfully",
        "data": build_expense_response(new_expense)
    }


# ==========================================
# GET ALL EXPENSES
# ==========================================

@router.get("/expenses")
def get_expenses(
    category: str | None = None,
    payment_mode: str | None = None,
    start_date: datetime | None = None,
    end_date: datetime | None = None,
    user_data=Depends(verify_firebase_token),
    db: Session = Depends(get_db)
):
    """
    Return all expenses of the authenticated user.
    """

    query = db.query(Expense).filter(
        Expense.firebase_uid == user_data["uid"]
    )

    if category:
        query = query.filter(
            Expense.category == category
        )

    if payment_mode:
        query = query.filter(
            Expense.payment_mode == payment_mode
        )

    if start_date:
        query = query.filter(
            Expense.occurred_at >= start_date
        )

    if end_date:
        query = query.filter(
            Expense.occurred_at <= end_date
        )

    expenses = (
        query
        .order_by(Expense.occurred_at.desc())
        .all()
    )

    return {
        "success": True,
        "message": "Expenses fetched successfully",
        "data": [
            build_expense_response(expense)
            for expense in expenses
        ]
    }


# ==========================================
# UPDATE EXPENSE
# ==========================================

@router.put("/expenses/{expense_id}")
def update_expense(
    expense_id: int,
    expense_data: ExpenseUpdate,
    user_data=Depends(verify_firebase_token),
    db: Session = Depends(get_db)
):
    """
    Update an existing expense.
    Supports partial updates.
    """

    expense = get_expense_by_id(
        db=db,
        expense_id=expense_id,
        firebase_uid=user_data["uid"]
    )

    if not expense:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    update_data = expense_data.model_dump(
        exclude_unset=True
    )

    if (
        "category" not in update_data
        and (
            "title" in update_data
            or "description" in update_data
        )
    ):
        title = update_data.get(
            "title",
            expense.title
        )

        description = update_data.get(
            "description",
            expense.description
        )

        update_data["category"] = categorize_expense(
            title,
            description
        )

    for field, value in update_data.items():
        setattr(expense, field, value)

    db.commit()
    db.refresh(expense)

    return {
        "success": True,
        "message": "Expense updated successfully",
        "data": build_expense_response(expense)
    }

# ==========================================
# DELETE EXPENSE
# ==========================================

@router.delete("/expenses/{expense_id}")
def remove_expense(
    expense_id: int,
    user_data=Depends(verify_firebase_token),
    db: Session = Depends(get_db)
):
    """
    Delete an expense.
    """

    deleted = delete_expense(
        db=db,
        expense_id=expense_id,
        firebase_uid=user_data["uid"]
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return {
        "success": True,
        "message": "Expense deleted successfully"
    }