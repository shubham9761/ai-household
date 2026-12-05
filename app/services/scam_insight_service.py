from sqlalchemy.orm import Session

from app.models.ai_insight import (
    AIInsight
)


def save_scam_insight(
    db: Session,
    insight_text: str
):

    new_insight = AIInsight(

        insight_type="scam_analysis",

        insight_text=insight_text
    )

    db.add(new_insight)

    db.commit()

    db.refresh(new_insight)

    return new_insight