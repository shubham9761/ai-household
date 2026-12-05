from sqlalchemy.orm import Session

from app.models.ai_insight import AIInsight


def save_ai_insight(
    db: Session,
    firebase_uid: str,
    insight_type: str,
    insight_text: str
):

    new_insight = AIInsight(

        firebase_uid=firebase_uid,

        insight_type=insight_type,

        insight_text=insight_text

    )

    db.add(new_insight)

    db.commit()

    db.refresh(new_insight)

    return new_insight


def get_recent_ai_insights(
    db: Session,
    firebase_uid: str,
    limit: int = 5
):

    insights = (

        db.query(AIInsight)

        .filter(
            AIInsight.firebase_uid == firebase_uid
        )

        .order_by(
            AIInsight.created_at.desc()
        )

        .limit(limit)

        .all()

    )

    return insights