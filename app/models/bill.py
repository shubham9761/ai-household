from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Date,
    DateTime
)

from datetime import (
    date,
    datetime
)

from app.db.base import Base


class Bill(Base):

    __tablename__ = "bills"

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
        nullable=True
    )

    due_date = Column(
        Date,
        nullable=False,
        default=date.today
    )

    status = Column(
        String,
        nullable=False,
        default="Unpaid"
    )

    notes = Column(
        String,
        nullable=True
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )