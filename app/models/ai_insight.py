from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime
)

from datetime import datetime

from app.db.base import Base


class AIInsight(Base):

    __tablename__ = "ai_insights"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    firebase_uid = Column(
        String,
        nullable=False,
        index=True
    )

    insight_type = Column(
        String,
        nullable=False
    )

    insight_text = Column(
        String,
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )