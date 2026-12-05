from app.db.database import SessionLocal
from app.models.expense import Expense

db = SessionLocal()

expenses = db.query(Expense).all()

for expense in expenses:

    print(
        expense.id,
        expense.title,
        expense.amount,
        expense.category
    )