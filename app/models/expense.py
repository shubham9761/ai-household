from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    Text,
    func
)

from sqlalchemy.dialects.postgresql import ARRAY

from app.db.base import Base


class Expense(Base):
    __tablename__ = "expenses"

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

    title = Column(
        String,
        nullable=False
    )

    amount = Column(
        Float,
        nullable=False
    )

    category = Column(
        String,
        nullable=True,
        index=True
    )

    description = Column(
        Text,
        nullable=True
    )

    # New Fields

    payment_mode = Column(
        String,
        nullable=True
    )

    tags = Column(
        ARRAY(String),
        nullable=True
    )

    occurred_at = Column(
        DateTime,
        nullable=True,
        index=True
    )

    attachment = Column(
        String,
        nullable=True
    )

    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )