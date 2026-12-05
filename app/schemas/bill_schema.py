from datetime import date, datetime
from typing import Optional, List

from pydantic import BaseModel, ConfigDict


# ==========================================================
# CREATE BILL
# ==========================================================

class BillCreate(BaseModel):
    title: str
    amount: float
    category: Optional[str] = None
    due_date: date
    notes: Optional[str] = None


# ==========================================================
# UPDATE BILL
# ==========================================================

class BillUpdate(BaseModel):
    title: Optional[str] = None
    amount: Optional[float] = None
    category: Optional[str] = None
    due_date: Optional[date] = None
    status: Optional[str] = None
    notes: Optional[str] = None


# ==========================================================
# UPDATE BILL STATUS
# ==========================================================

class BillStatusUpdate(BaseModel):
    status: str


# ==========================================================
# BILL RESPONSE
# ==========================================================

class BillResponse(BaseModel):

    id: int
    firebase_uid: str
    title: str
    amount: float
    category: Optional[str]
    due_date: date
    status: str
    notes: Optional[str]
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )


# ==========================================================
# BILL LIST RESPONSE
# ==========================================================

class BillListResponse(BaseModel):

    success: bool
    message: str
    data: List[BillResponse]


# ==========================================================
# SINGLE BILL RESPONSE
# ==========================================================

class SingleBillResponse(BaseModel):

    success: bool
    message: str
    data: BillResponse


# ==========================================================
# DELETE RESPONSE
# ==========================================================

class DeleteBillResponse(BaseModel):

    success: bool
    message: str