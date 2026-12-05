from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.firebase.firebase_config import *

from app.api.users import (
    router as users_router
)

from app.api.expenses import (
    router as expenses_router
)

from app.api.ai_test import (
    router as ai_router
)

from app.api.expense_ai import (
    router as expense_ai_router
)

from app.api.financial_coach import (
    router as financial_coach_router
)

from app.api.monthly_report import (
    router as monthly_report_router
)

from app.api.personalized_recommendations import (
    router as personalized_recommendation_router
)

from app.api.conversation_history_api import (
    router as conversation_history_router
)

from app.api.financial_workflow import (
    router as financial_workflow_router
)

from app.api.grocery_ai import (
    router as grocery_ai_router
)

from app.api.medical_ai import (
    router as medical_ai_router
)

from app.api.scam_shield_ai import (
    router as scam_shield_router
)

from app.api.pet_care_ai import (
    router as pet_care_router
)

from app.api.auth import (
    router as auth_router
)

from app.api.dashboard import (
    router as dashboard_router
)

from app.api.dashboard_analytics import (
    router as dashboard_analytics_router
)

from app.api.chat import (
    router as chat_router
)

from app.api.income import (
    router as income_router
)

from app.api.financial_health import (
    router as financial_health_router
)

from app.api.bills import (
    router as bills_router
)

from app.api.upload import (
    router as upload_router
)

# ==========================================================
# TRANSACTION TIMELINE API
# ==========================================================

from app.api.transactions import (
    router as transactions_router
)


app = FastAPI(
    title="Famxa Backend API",
    description="""
Backend APIs for Famxa, an AI-powered household assistant platform.

Current modules include:
- User Authentication
- Expense Management
- Income Management
- Transaction Timeline
- Financial Health
- Grocery Savings AI
- Medical Bill AI
- Scam Shield AI
- Pet Care AI
- AI Chat Assistant
""",
    version="1.0.0",
)


# ==========================================================
# STATIC FILES
# ==========================================================

app.mount(
    "/uploads",
    StaticFiles(directory="uploads"),
    name="uploads"
)


# ==========================================================
# USER APIs
# ==========================================================

app.include_router(users_router)


# ==========================================================
# EXPENSE APIs
# ==========================================================

app.include_router(expenses_router)


# ==========================================================
# AI TEST
# ==========================================================

app.include_router(ai_router)


# ==========================================================
# EXPENSE AI
# ==========================================================

app.include_router(expense_ai_router)


# ==========================================================
# FINANCIAL COACH AI
# ==========================================================

app.include_router(financial_coach_router)


# ==========================================================
# MONTHLY REPORT AI
# ==========================================================

app.include_router(monthly_report_router)


# ==========================================================
# PERSONALIZED RECOMMENDATIONS AI
# ==========================================================

app.include_router(personalized_recommendation_router)


# ==========================================================
# CONVERSATION HISTORY
# ==========================================================

app.include_router(conversation_history_router)


# ==========================================================
# FINANCIAL WORKFLOW
# ==========================================================

app.include_router(financial_workflow_router)


# ==========================================================
# GROCERY AI
# ==========================================================

app.include_router(grocery_ai_router)


# ==========================================================
# MEDICAL AI
# ==========================================================

app.include_router(medical_ai_router)


# ==========================================================
# SCAM SHIELD AI
# ==========================================================

app.include_router(scam_shield_router)


# ==========================================================
# PET CARE AI
# ==========================================================

app.include_router(pet_care_router)


# ==========================================================
# AUTHENTICATION
# ==========================================================

app.include_router(auth_router)


# ==========================================================
# DASHBOARD
# ==========================================================

app.include_router(dashboard_router)


# ==========================================================
# DASHBOARD ANALYTICS
# ==========================================================

app.include_router(dashboard_analytics_router)


# ==========================================================
# CHAT
# ==========================================================

app.include_router(chat_router)


# ==========================================================
# INCOME
# ==========================================================

app.include_router(income_router)


# ==========================================================
# FINANCIAL HEALTH
# ==========================================================

app.include_router(financial_health_router)


# ==========================================================
# BILLS
# ==========================================================

app.include_router(bills_router)


# ==========================================================
# FILE UPLOAD
# ==========================================================

app.include_router(upload_router)


# ==========================================================
# TRANSACTION TIMELINE
# ==========================================================

app.include_router(transactions_router)


# ==========================================================
# ROOT
# ==========================================================

@app.get("/")
def root():
    return {
        "message": "Backend Running Successfully"
    }