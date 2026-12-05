from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime
)

from sqlalchemy.sql import func

from app.db.base import Base


class Attachment(Base):
    """
    Stores metadata for every uploaded file.

    The actual file is stored on disk (or cloud storage).
    This table stores information required for:
        - AI Memory
        - File History
        - Future Search
        - Context Retrieval
    """

    __tablename__ = "attachments"

    # ==========================================
    # PRIMARY KEY
    # ==========================================

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    # ==========================================
    # USER INFORMATION
    # ==========================================

    firebase_uid = Column(
        String,
        nullable=False,
        index=True
    )

    # ==========================================
    # FILE INFORMATION
    # ==========================================

    file_name = Column(
        String,
        nullable=False
    )

    file_path = Column(
        String,
        nullable=False
    )

    media_type = Column(
        String,
        nullable=False
    )

    # ==========================================
    # AI ANALYSIS
    # ==========================================

    document_type = Column(
        String,
        nullable=True
    )

    ai_route = Column(
        String,
        nullable=True
    )

    extracted_text = Column(
        Text,
        nullable=True
    )

    ai_summary = Column(
        Text,
        nullable=True
    )

    # ==========================================
    # TIMESTAMP
    # ==========================================

    uploaded_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )