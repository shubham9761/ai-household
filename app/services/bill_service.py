from datetime import date
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.bill import Bill
from app.schemas.bill_schema import (
    BillCreate,
    BillUpdate
)


# ==========================================================
# CREATE BILL
# ==========================================================

def create_bill(
    db: Session,
    bill_data: BillCreate,
    firebase_uid: str
):
    """
    Create a new bill for the authenticated user.
    """

    bill = Bill(
        firebase_uid=firebase_uid,
        title=bill_data.title,
        amount=bill_data.amount,
        category=bill_data.category,
        due_date=bill_data.due_date,
        notes=bill_data.notes
    )

    db.add(bill)
    db.commit()
    db.refresh(bill)

    return bill


# ==========================================================
# GET ALL BILLS
# ==========================================================

def get_all_bills(
    db: Session,
    firebase_uid: str
):
    """
    Return all bills for the authenticated user.
    """

    return (
        db.query(Bill)
        .filter(
            Bill.firebase_uid == firebase_uid
        )
        .order_by(
            Bill.due_date.asc()
        )
        .all()
    )


# ==========================================================
# GET BILL BY ID
# ==========================================================

def get_bill_by_id(
    db: Session,
    bill_id: int,
    firebase_uid: str
):
    """
    Return a single bill.
    """

    return (
        db.query(Bill)
        .filter(
            Bill.id == bill_id,
            Bill.firebase_uid == firebase_uid
        )
        .first()
    )


# ==========================================================
# UPDATE BILL
# ==========================================================

def update_bill(
    db: Session,
    bill: Bill,
    bill_data: BillUpdate
):
    """
    Update an existing bill.
    """

    update_data = bill_data.model_dump(
        exclude_unset=True
    )

    for field, value in update_data.items():
        setattr(
            bill,
            field,
            value
        )

    db.commit()
    db.refresh(bill)

    return bill


# ==========================================================
# DELETE BILL
# ==========================================================

def delete_bill(
    db: Session,
    bill: Bill
):
    """
    Delete a bill.
    """

    db.delete(bill)
    db.commit()


# ==========================================================
# UPDATE BILL STATUS
# ==========================================================

def update_bill_status(
    db: Session,
    bill: Bill,
    status: str
):
    """
    Mark bill as Paid or Unpaid.
    """

    bill.status = status

    db.commit()
    db.refresh(bill)

    return bill


# ==========================================================
# DASHBOARD ANALYTICS
# ==========================================================

def get_total_unpaid_bills(
    db: Session,
    firebase_uid: str
):
    """
    Return total amount of unpaid bills.
    """

    total = (
        db.query(
            func.sum(Bill.amount)
        )
        .filter(
            Bill.firebase_uid == firebase_uid,
            Bill.status == "Unpaid"
        )
        .scalar()
    )

    return float(total or 0)


def get_upcoming_bills(
    db: Session,
    firebase_uid: str,
    limit: int = 5
):
    """
    Return upcoming unpaid bills ordered by due date.
    """

    bills = (
        db.query(Bill)
        .filter(
            Bill.firebase_uid == firebase_uid,
            Bill.status == "Unpaid",
            Bill.due_date >= date.today()
        )
        .order_by(
            Bill.due_date.asc()
        )
        .limit(limit)
        .all()
    )

    upcoming_bills = []

    for bill in bills:

        upcoming_bills.append(
            {
                "id": bill.id,
                "title": bill.title,
                "amount": float(bill.amount),
                "category": bill.category,
                "due_date": bill.due_date,
                "status": bill.status
            }
        )

    return upcoming_bills