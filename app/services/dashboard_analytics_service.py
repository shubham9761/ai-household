"""
Analytics carousel builder.

Returns exactly five cards in display order. Card values are derived from real
stored data wherever it exists and are never invented:

    Money Saver     -> income/expense aggregation            (real)
    Smart Grocery   -> current-month grocery-category spend   (real)
    Medical         -> current-month medical-category spend   (cost real; scores neutral)
    Pet Care        -> current-month pet-keyword spend         (cost real; scores neutral)
    Scam Shield     -> no data source yet                      (stub, enabled=false)

Qualitative fields with no backing source (preventive_score, pet_health_score,
security_score, etc.) are returned as neutral defaults, and the card's `enabled`
flag reflects whether real data exists, so the client can hide empty modules.
"""

from sqlalchemy import func, text
from sqlalchemy.orm import Session

from app.models.expense import Expense
from app.services.income_service import get_income_summary
from app.services.expense_service import get_expense_summary
from app.services.grocery_service import calculate_grocery_metrics
from app.services.medical_service import calculate_medical_metrics
from app.services.pet_service import calculate_pet_metrics


# ==========================================================
# HELPERS
# ==========================================================

def _current_month_expenses(db: Session, firebase_uid: str):
    """All of the user's expenses whose created_at falls in the current month."""
    return (
        db.query(Expense)
        .filter(
            Expense.firebase_uid == firebase_uid,
            func.date_trunc("month", Expense.created_at)
            == func.date_trunc("month", func.now()),
        )
        .all()
    )


def _count_active_months(db: Session, firebase_uid: str) -> int:
    """
    Number of distinct calendar months that contain any income or expense.
    Used to turn lifetime savings into a true monthly average.
    """
    expense_months = (
        db.query(func.date_trunc("month", Expense.created_at))
        .filter(Expense.firebase_uid == firebase_uid)
        .distinct()
        .all()
    )
    months = {row[0] for row in expense_months if row[0] is not None}
    return max(len(months), 1)


def _format_signed_percent(current: float, previous: float) -> str:
    """'+18%' / '-6%' / 'New' style trend text for the Money Saver card."""
    if previous == 0:
        return "New" if current != 0 else "0%"
    pct = round((current - previous) / abs(previous) * 100)
    sign = "+" if pct > 0 else ""
    return f"{sign}{pct}%"


# ==========================================================
# BUILDER
# ==========================================================

def get_dashboard_analytics_cards(db: Session, firebase_uid: str) -> list:
    income = get_income_summary(db=db, firebase_uid=firebase_uid)
    expenses = get_expense_summary(db=db, firebase_uid=firebase_uid)

    month_expenses = _current_month_expenses(db, firebase_uid)

    # ---- Money Saver -------------------------------------------------
    cur_savings = round(income["current_month"] - expenses["current_month"], 2)
    prev_savings = round(income["previous_month"] - expenses["previous_month"], 2)
    months_active = _count_active_months(db, firebase_uid)
    lifetime_savings = income["total"] - expenses["total"]
    monthly_average = round(lifetime_savings / months_active, 2)

    money_saver = {
        "type": "money_saver",
        "enabled": True,
        "title": "Money Saver",
        "saved_amount": cur_savings,
        "monthly_average": monthly_average,
        "saving_trend": _format_signed_percent(cur_savings, prev_savings),
    }

    # ---- Smart Grocery ----------------------------------------------
    grocery = calculate_grocery_metrics(month_expenses)
    grocery_spend = grocery["total_grocery_spending"]
    grocery_savings = grocery["estimated_savings"]
    optimization_score = 0
    if grocery_spend > 0:
        optimization_score = max(
            0,
            min(100, int(100 - (grocery_savings / grocery_spend) * 100)),
        )

    smart_grocery = {
        "type": "smart_grocery",
        "enabled": grocery_spend > 0,
        "title": "Smart Grocery",
        "monthly_grocery_spending": grocery_spend,
        "potential_savings": grocery_savings,
        "optimization_score": optimization_score,
    }

    # ---- Medical -----------------------------------------------------
    medical = calculate_medical_metrics(month_expenses)
    medical_cost = round(medical["total_medical_spending"], 2)

    medical_card = {
        "type": "medical",
        "enabled": medical_cost > 0,
        "title": "Medical Expenses",
        "monthly_medical_cost": medical_cost,
        "preventive_score": 0,          # no real source yet
        "health_expense_trend": "flat",
    }

    # ---- Pet Care ----------------------------------------------------
    pet = calculate_pet_metrics(month_expenses)
    pet_cost = round(pet["total_pet_spending"], 2)

    pet_card = {
        "type": "pet_care",
        "enabled": pet_cost > 0,
        "title": "Pet Care",
        "monthly_pet_cost": pet_cost,
        "vaccination_status": "Unknown",
        "pet_health_score": 0,
    }

    # ---- Scam Shield (no data source yet) ---------------------------
    scam_shield = {
        "type": "scam_shield",
        "enabled": False,
        "title": "Scam Shield",
        "blocked_scams": 0,
        "security_score": 0,
        "risk_level": "Unknown",
    }

    return [
        money_saver,
        smart_grocery,
        medical_card,
        pet_card,
        scam_shield,
    ]