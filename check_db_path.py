import os
from app.db.database import DATABASE_URL

print("DATABASE URL:", DATABASE_URL)
print("CURRENT DIRECTORY:", os.getcwd())
print(
    "EXPECTED DB:",
    os.path.abspath("household_ai.db")
)