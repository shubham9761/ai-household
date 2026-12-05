import os

print("RUNNING FILE:")
print(os.path.abspath(__file__))

from app.db.database import engine

from app.db.base import Base

# ==========================================================
# IMPORT ALL MODELS
# ==========================================================

from app.models.user import User
from app.models.expense import Expense
from app.models.income import Income
from app.models.bill import Bill
from app.models.ai_insight import AIInsight
from app.models.conversation_history import ConversationHistory
from app.models.attachment import Attachment

# ==========================================================
# CREATE TABLES
# ==========================================================

print("TABLES REGISTERED:")
print(Base.metadata.tables.keys())

Base.metadata.create_all(bind=engine)

print("======================================")
print("Database tables created successfully.")
print("======================================")