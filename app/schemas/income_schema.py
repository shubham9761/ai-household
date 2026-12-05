from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field, ConfigDict


# ==========================================
# BASE INCOME SCHEMA
# ==========================================

class IncomeBase(BaseModel):
    source: Optional[str] = None

    amount: Optional[float] = Field(
        default=None,
        gt=0,
        description="Income amount must be greater than zero."
    )

    frequency: Optional[str] = None

    category: Optional[str] = None

    description: Optional[str] = None

    payment_mode: Optional[str] = None

    tags: Optional[List[str]] = None

    occurred_at: Optional[datetime] = None

    attachment: Optional[str] = None


# ==========================================
# CREATE INCOME
# ==========================================

class IncomeCreate(IncomeBase):
    source: str

    amount: float = Field(
        gt=0,
        description="Income amount must be greater than zero."
    )

    frequency: str


# ==========================================
# UPDATE INCOME
# ==========================================

class IncomeUpdate(IncomeBase):
    pass


# ==========================================
# RESPONSE SCHEMA
# ==========================================

class IncomeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int

    firebase_uid: str

    source: str

    amount: float

    frequency: str

    category: Optional[str]

    description: Optional[str]

    payment_mode: Optional[str]

    tags: Optional[List[str]]

    occurred_at: Optional[datetime]

    attachment: Optional[str]

    created_at: datetime