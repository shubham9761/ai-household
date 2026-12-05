from sqlalchemy.orm import Session

from app.models.expense import Expense
from app.models.ai_insight import AIInsight


def get_personalized_context(
    db: Session,
    firebase_uid: str
):

    expenses = (
        db.query(Expense)
        .filter(
            Expense.firebase_uid
            == firebase_uid
        )
        .all()
    )

    if not expenses:

        return {
            "total_spending": 0,
            "expense_count": 0,
            "highest_category": "None",
            "highest_category_amount": 0,
            "estimated_monthly_savings": 0,
            "recent_ai_insights": []
        }

    total_spending = 0

    category_totals = {}

    for expense in expenses:

        total_spending += expense.amount

        category = (
            expense.category
            or "Other"
        )

        if category not in category_totals:

            category_totals[category] = 0

        category_totals[category] += (
            expense.amount
        )

    highest_category = max(
        category_totals,
        key=category_totals.get
    )

    highest_category_amount = (
        category_totals[
            highest_category
        ]
    )

    estimated_monthly_savings = round(
        total_spending * 0.15,
        2
    )

    recent_insights = (
        db.query(AIInsight)
        .order_by(
            AIInsight.created_at.desc()
        )
        .limit(3)
        .all()
    )

    insight_list = []

    for insight in recent_insights:

        insight_list.append(
            insight.insight_text
        )

    return {

        "total_spending":
            round(total_spending, 2),

        "expense_count":
            len(expenses),

        "highest_category":
            highest_category,

        "highest_category_amount":
            round(
                highest_category_amount,
                2
            ),

        "estimated_monthly_savings":
            estimated_monthly_savings,

        "recent_ai_insights":
            insight_list
    }