from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field, ConfigDict


# ==========================================
# BASE EXPENSE SCHEMA
# ==========================================

class ExpenseBase(BaseModel):
    title: Optional[str] = None

    amount: Optional[float] = Field(
        default=None,
        gt=0,
        description="Expense amount must be greater than zero."
    )

    category: Optional[str] = None

    description: Optional[str] = None

    payment_mode: Optional[str] = None

    tags: Optional[List[str]] = None

    occurred_at: Optional[datetime] = None

    attachment: Optional[str] = None


# ==========================================
# CREATE EXPENSE
# ==========================================

class ExpenseCreate(ExpenseBase):
    title: str

    amount: float = Field(
        gt=0,
        description="Expense amount must be greater than zero."
    )


# ==========================================
# UPDATE EXPENSE
# ==========================================

class ExpenseUpdate(ExpenseBase):
    pass


# ==========================================
# RESPONSE SCHEMA
# ==========================================

class ExpenseResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int

    firebase_uid: str

    title: str

    amount: float

    category: Optional[str]

    description: Optional[str]

    payment_mode: Optional[str]

    tags: Optional[List[str]]

    occurred_at: Optional[datetime]

    attachment: Optional[str]

    created_at: datetime