from datetime import datetime
from typing import List
from typing import Optional
from typing import Literal

from pydantic import BaseModel


# ==========================================================
# SINGLE TRANSACTION
# ==========================================================

class TransactionResponse(BaseModel):

    id: int

    transaction_type: Literal[
        "expense",
        "income"
    ]

    firebase_uid: str

    title: str

    amount: float

    category: Optional[str] = None

    description: Optional[str] = None

    payment_mode: Optional[str] = None

    tags: List[str] = []

    occurred_at: Optional[datetime] = None

    created_at: datetime

    attachment: Optional[str] = None

    class Config:

        from_attributes = True


# ==========================================================
# LIST RESPONSE
# ==========================================================

class TransactionListResponse(BaseModel):

    success: bool

    message: str

    data: List[TransactionResponse]