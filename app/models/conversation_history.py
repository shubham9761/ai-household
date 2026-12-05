from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime
)

from datetime import datetime

from app.db.base import Base


class ConversationHistory(Base):

    __tablename__ = "conversation_history"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    firebase_uid = Column(
        String,
        nullable=True
    )

    user_message = Column(
        String,
        nullable=False
    )

    ai_response = Column(
        String,
        nullable=False
    )

    intent = Column(
        String,
        nullable=True
    )

    safety_flag = Column(
        String,
        nullable=True
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )