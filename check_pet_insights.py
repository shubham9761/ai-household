from app.db.database import SessionLocal

from app.models.ai_insight import (
    AIInsight
)

db = SessionLocal()

insights = db.query(
    AIInsight
).all()

for insight in insights:

    print(

        insight.id,

        insight.insight_type
    )

db.close()