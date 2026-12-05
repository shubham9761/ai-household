from sqlalchemy.orm import Session
from sqlalchemy import func, text

from app.models.income import Income


# ==========================================================
# CRUD FUNCTIONS
# ==========================================================

def get_all_income(
    db: Session,
    firebase_uid: str
):
    """
    Return all income records for the authenticated user.
    """

    return (
        db.query(Income)
        .filter(
            Income.firebase_uid == firebase_uid
        )
        .order_by(
            Income.created_at.desc()
        )
        .all()
    )


def get_income_by_id(
    db: Session,
    income_id: int,
    firebase_uid: str
):
    """
    Return a single income record belonging to the authenticated user.
    """

    return (
        db.query(Income)
        .filter(
            Income.id == income_id,
            Income.firebase_uid == firebase_uid
        )
        .first()
    )


def delete_income(
    db: Session,
    income: Income
):
    """
    Delete an income record.
    """

    db.delete(income)
    db.commit()


# ==========================================================
# DASHBOARD ANALYTICS
# ==========================================================

def get_total_income(
    db: Session,
    firebase_uid: str
):
    """
    Return the lifetime total income of the authenticated user.
    """

    total = (
        db.query(
            func.coalesce(
                func.sum(Income.amount),
                0
            )
        )
        .filter(
            Income.firebase_uid == firebase_uid
        )
        .scalar()
    )

    return float(total)


def get_recent_income(
    db: Session,
    firebase_uid: str,
    limit: int = 5
):
    """
    Return the most recent income records.
    """

    return (
        db.query(Income)
        .filter(
            Income.firebase_uid == firebase_uid
        )
        .order_by(
            Income.created_at.desc()
        )
        .limit(limit)
        .all()
    )


def get_income_summary(
    db: Session,
    firebase_uid: str
):
    """
    Return dashboard income analytics.

    Includes:
    - Lifetime income
    - Current month income
    - Previous month income
    - Difference
    - Percentage change
    - Trend
    """

    # ------------------------------------------------------
    # Lifetime Income
    # ------------------------------------------------------

    lifetime_income = get_total_income(
        db=db,
        firebase_uid=firebase_uid
    )

    # ------------------------------------------------------
    # Current Month Income
    # ------------------------------------------------------

    current_month_income = (
        db.query(
            func.coalesce(
                func.sum(Income.amount),
                0
            )
        )
        .filter(
            Income.firebase_uid == firebase_uid,
            func.date_trunc(
                "month",
                Income.created_at
            ) == func.date_trunc(
                "month",
                func.now()
            )
        )
        .scalar()
    )

    current_month_income = float(current_month_income)

    # ------------------------------------------------------
    # Previous Month Income
    # ------------------------------------------------------

    previous_month_income = (
        db.query(
            func.coalesce(
                func.sum(Income.amount),
                0
            )
        )
        .filter(
            Income.firebase_uid == firebase_uid,
            func.date_trunc(
                "month",
                Income.created_at
            ) == func.date_trunc(
                "month",
                func.now() - text("INTERVAL '1 month'")
            )
        )
        .scalar()
    )

    previous_month_income = float(previous_month_income)

    # ------------------------------------------------------
    # Difference
    # ------------------------------------------------------

    difference = round(
        current_month_income - previous_month_income,
        2
    )

    # ------------------------------------------------------
    # Percentage Change
    # ------------------------------------------------------

    if previous_month_income == 0:

        change_percentage = None

        if current_month_income > 0:
            trend = "NEW"
        else:
            trend = "FLAT"

    else:

        change_percentage = round(
            (
                difference /
                previous_month_income
            ) * 100,
            2
        )

        if difference > 0:
            trend = "UP"

        elif difference < 0:
            trend = "DOWN"

        else:
            trend = "FLAT"

    # ------------------------------------------------------
    # Return Dashboard Summary
    # ------------------------------------------------------

    return {

        "total": lifetime_income,

        "current_month": current_month_income,

        "previous_month": previous_month_income,

        "difference": difference,

        "change_percentage": change_percentage,

        "trend": trend

    }