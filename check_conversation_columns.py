import sqlite3
import os

DB_PATH = r"d:\Flight Budgett_AI household\backend\household_ai.db"

print("DATABASE:")
print(DB_PATH)

print("\nFILE EXISTS:")
print(os.path.exists(DB_PATH))

conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()

print("\nTABLES:")

cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
)

tables = cursor.fetchall()

for table in tables:
    print(table)

print("\nCONVERSATION_HISTORY COLUMNS:")

cursor.execute(
    "PRAGMA table_info(conversation_history)"
)

for column in cursor.fetchall():
    print(column)

conn.close()