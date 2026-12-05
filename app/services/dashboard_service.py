"""
Dashboard orchestration + presentation.

This service assembles the Home screen payload so the Flutter client renders it
directly: no percentage math, no string building, no icon/color decisions, no
date formatting on the device.

It intentionally keeps the *aggregation* in the domain services
(income/expense/financial-health) and does only the light **presentation
mapping** the UI cards need (comparison strings, icon/color tokens, relative
time). That is the correct home for view-model shaping in a layered API.
"""

from datetime import datetime, timedelta
from sqlalchemy.orm import Session

from app.services.user_service import get_user_profile
from app.services.income_service import get_income_summary
from app.services.expense_service import (
    get_expense_summary,
    get_category_breakdown,
    get_recent_transactions,
)
from app.services.bill_service import (
    get_total_unpaid_bills,
    get_upcoming_bills,
)
from app.services.financial_health_service import calculate_financial_health


# ==========================================================
# PRESENTATION MAPS  (theme-agnostic tokens, not hex/asset paths)
# ==========================================================

# Normalised category -> (icon token, color token)
_CATEGORY_PRESENTATION = {
    "housing": ("home", "info"),
    "rent": ("home", "info"),
    "food": ("cart", "warning"),
    "groceries": ("cart", "warning"),
    "food & groceries": ("cart", "warning"),
    "transportation": ("car", "success"),
    "transport": ("car", "success"),
    "shopping": ("tag", "pink"),
    "entertainment": ("play", "muted"),
    "utilities": ("bolt", "info"),
    "medical": ("health", "danger"),
    "health": ("health", "danger"),
    "healthcare": ("health", "danger"),
    "insurance": ("shield", "info"),
}

_DEFAULT_PRESENTATION = ("receipt", "muted")


def _presentation_for(category: str):
    key = (category or "other").strip().lower()
    return _CATEGORY_PRESENTATION.get(key, _DEFAULT_PRESENTATION)


# ==========================================================
# GREETING
# ==========================================================

def get_greeting() -> str:
    hour = datetime.now().hour
    if hour < 12:
        return "Good morning"
    if hour < 17:
        return "Good afternoon"
    return "Good evening"


# ==========================================================
# TREND + COMPARISON TEXT
# ==========================================================

def _normalise_trend(raw_trend: str) -> str:
    """Domain services return UP/DOWN/FLAT/NEW; the UI wants lowercase tokens."""
    return {
        "UP": "up",
        "DOWN": "down",
        "FLAT": "flat",
        "NEW": "new",
    }.get((raw_trend or "").upper(), "flat")


def _comparison_text(trend: str, change_percentage) -> str:
    """
    Build the exact string the card shows, e.g. "4.2% up vs last month" or
    "6% lower than last month". Kept identical in style to the mock-ups so
    Flutter prints it verbatim.
    """
    if trend == "new":
        return "New this month"
    if trend == "flat" or change_percentage is None:
        return "No change vs last month"

    pct = abs(change_percentage)
    # Drop a trailing ".0" so "6.0%" reads as "6%".
    pct_text = f"{pct:g}"

    if trend == "up":
        return f"{pct_text}% up vs last month"
    return f"{pct_text}% lower than last month"


# ==========================================================
# RELATIVE TIME FOR TRANSACTIONS
# ==========================================================

def _format_transaction_time(dt: datetime) -> str:
    if dt is None:
        return ""

    now = datetime.utcnow()
    today = now.date()
    that_day = dt.date()

    time_part = dt.strftime("%I:%M %p").lstrip("0")

    if that_day == today:
        return f"Today, {time_part}"
    if that_day == today - timedelta(days=1):
        return f"Yesterday, {time_part}"
    # e.g. "Oct 24"
    return dt.strftime("%b %d").replace(" 0", " ")


def _normalise_status(raw_status: str) -> str:
    """
    The Expense table has no status column today, so the value is effectively
    "Completed". This mapper title-cases whatever comes in and leaves room for
    real values ("Pending", "AI Suggested") once a status column is added.
    """
    mapping = {
        "COMPLETED": "Completed",
        "PENDING": "Pending",
        "AI_SUGGESTED": "AI Suggested",
        "AI SUGGESTED": "AI Suggested",
    }
    if not raw_status:
        return "Completed"
    return mapping.get(raw_status.upper(), raw_status.title())


# ==========================================================
# CARD BUILDERS
# ==========================================================

def _build_greeting_card(user) -> dict:
    return {
        "user_name": user.full_name if user and user.full_name else "there",
        "greeting": get_greeting(),
        "avatar": None,  # User model has no avatar column; client shows initials
    }


def _build_income_card(income: dict) -> dict:
    trend = _normalise_trend(income["trend"])
    return {
        "total_income": income["current_month"],
        "income_change_percentage": income["change_percentage"],
        "income_trend": trend,
        "comparison_text": _comparison_text(trend, income["change_percentage"]),
    }


def _build_expense_card(expenses: dict) -> dict:
    trend = _normalise_trend(expenses["trend"])
    return {
        "total_expenses": expenses["current_month"],
        "expense_change_percentage": expenses["change_percentage"],
        "expense_trend": trend,
        "comparison_text": _comparison_text(trend, expenses["change_percentage"]),
        "tracked": True,
    }


def _build_financial_health_card(health: dict) -> dict:
    return {
        "financial_status": health["financial_status"],
        "health_score": health["health_score"],
        "health_score_max": health["health_score_max"],
        "status_percent": health["status_percent"],
        "expense_ratio": health["expense_ratio"],
        "monthly_savings": health["monthly_savings"],
        "status_color": health["status_color"],
        "status_badge": health["status_badge"],
    }


def _build_spending_categories(raw_breakdown: list) -> list:
    """
    `get_category_breakdown` already returns amount + percentage sorted desc.
    Here we only attach the icon/color tokens and the 0..1 progress value.
    """
    cards = []
    for row in raw_breakdown:
        icon, color = _presentation_for(row["category"])
        percentage = row["percentage"]
        cards.append({
            "category_name": row["category"],
            "amount": row["amount"],
            "percentage": percentage,
            "icon": icon,
            "color": color,
            "progress": round(percentage / 100.0, 4),
        })
    return cards


def _build_recent_transactions(raw_transactions: list) -> list:
    items = []
    for tx in raw_transactions:
        icon, _ = _presentation_for(tx.get("category"))
        items.append({
            "title": tx["title"],
            "category": tx.get("category") or "Other",
            "amount": tx["amount"],
            "time": _format_transaction_time(tx.get("date")),
            "status": _normalise_status(tx.get("status")),
            "icon": icon,
        })
    return items


def _build_upcoming_bills(raw_bills: list) -> list:
    """Retained for backward compatibility only."""
    bills = []
    for bill in raw_bills:
        due = bill.get("due_date")
        bills.append({
            "title": bill["title"],
            "amount": bill["amount"],
            "due_date": due.isoformat() if hasattr(due, "isoformat") else str(due),
        })
    return bills


# ==========================================================
# DASHBOARD SUMMARY (orchestration)
# ==========================================================

def get_dashboard_summary(db: Session, firebase_uid: str) -> dict:
    """
    Assemble the full Home screen payload. All card amounts are current-month.
    """

    user = get_user_profile(db=db, firebase_uid=firebase_uid)

    income = get_income_summary(db=db, firebase_uid=firebase_uid)
    expenses = get_expense_summary(db=db, firebase_uid=firebase_uid)

    # Current-month framing -> matches the UI (12,850 / 4,920 / 7,930).
    month_income = income["current_month"]
    month_expenses = expenses["current_month"]

    health = calculate_financial_health(
        total_income=month_income,
        total_expenses=month_expenses,
    )

    net_balance = round(month_income - month_expenses, 2)

    spending_breakdown = get_category_breakdown(db=db, firebase_uid=firebase_uid)
    recent = get_recent_transactions(db=db, firebase_uid=firebase_uid, limit=5)

    # Retained-only extras.
    total_bills = get_total_unpaid_bills(db=db, firebase_uid=firebase_uid)
    upcoming = get_upcoming_bills(db=db, firebase_uid=firebase_uid, limit=5)

    return {
        "greeting": _build_greeting_card(user),
        "income": _build_income_card(income),
        "expenses": _build_expense_card(expenses),
        "net_balance": {
            "net_balance": net_balance,
            "subtitle": "Available this month",
        },
        "financial_health": _build_financial_health_card(health),
        "spending_categories": _build_spending_categories(spending_breakdown),
        "recent_transactions": _build_recent_transactions(recent),

        # ---- retained for backward compatibility ----
        "total_bills": total_bills,
        "upcoming_bills": _build_upcoming_bills(upcoming),
    }