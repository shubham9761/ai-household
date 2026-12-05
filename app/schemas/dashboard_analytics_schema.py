"""
Analytics carousel schemas.

Exactly five cards, in display order:
    Money Saver, Smart Grocery, Medical Expenses, Pet Care, Scam Shield.

There is NO Budget module, so no budget field appears anywhere.

Each card carries only the metrics its UI card shows, plus an `enabled` flag.
`enabled` is additive: cards backed by real data are true; cards whose module
has no data yet are false so the client can hide them without an app release.
Money is returned as plain JSON numbers.
"""

from typing import Literal, Union

from pydantic import BaseModel


# ==========================================================
# 1. MONEY SAVER
# ==========================================================

class MoneySaverCard(BaseModel):
    type: Literal["money_saver"] = "money_saver"
    enabled: bool = True
    title: str = "Money Saver"

    saved_amount: float          # this-month net savings
    monthly_average: float       # average monthly savings to date
    saving_trend: str            # pre-formatted, e.g. "+18%" | "-6%" | "New"


# ==========================================================
# 2. SMART GROCERY
# ==========================================================

class SmartGroceryCard(BaseModel):
    type: Literal["smart_grocery"] = "smart_grocery"
    enabled: bool = True
    title: str = "Smart Grocery"

    monthly_grocery_spending: float
    potential_savings: float
    optimization_score: int      # 0 - 100


# ==========================================================
# 3. MEDICAL EXPENSES
# ==========================================================

class MedicalCard(BaseModel):
    type: Literal["medical"] = "medical"
    enabled: bool = False
    title: str = "Medical Expenses"

    monthly_medical_cost: float
    preventive_score: int        # 0 - 100 (0 until a real source feeds it)
    health_expense_trend: str    # "up" | "down" | "flat"


# ==========================================================
# 4. PET CARE
# ==========================================================

class PetCareCard(BaseModel):
    type: Literal["pet_care"] = "pet_care"
    enabled: bool = False
    title: str = "Pet Care"

    monthly_pet_cost: float
    vaccination_status: str      # e.g. "Current" | "Unknown"
    pet_health_score: int        # 0 - 100


# ==========================================================
# 5. SCAM SHIELD
# ==========================================================

class ScamShieldCard(BaseModel):
    type: Literal["scam_shield"] = "scam_shield"
    enabled: bool = False
    title: str = "Scam Shield"

    blocked_scams: int
    security_score: int          # 0 - 100
    risk_level: str              # "Low" | "Medium" | "High" | "Unknown"


# ==========================================================
# RESPONSE
# ==========================================================

AnalyticsCard = Union[
    MoneySaverCard,
    SmartGroceryCard,
    MedicalCard,
    PetCareCard,
    ScamShieldCard,
]


class DashboardAnalyticsResponse(BaseModel):
    success: bool
    message: str
    data: list[AnalyticsCard]