import sqlite3

DB_PATH = r"d:\Flight Budgett_AI household\backend\household_ai.db"

print("DATABASE:")
print(DB_PATH)

conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()

cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table';"
)

tables = cursor.fetchall()

print("\nTABLES FOUND:\n")

for table in tables:
    print(table)

cursor.execute(
    "PRAGMA table_info(users)"
)

columns = cursor.fetchall()

print("\nUSERS TABLE COLUMNS:\n")

for column in columns:
    print(column)

conn.close()