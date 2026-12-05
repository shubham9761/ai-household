import psycopg2
import os

from dotenv import load_dotenv

load_dotenv()

print("DATABASE_URL:")
print(os.getenv("DATABASE_URL"))

database_url = os.getenv("DATABASE_URL")

database_url = database_url.replace(
    "postgresql+psycopg2://",
    "postgresql://"
)

conn = psycopg2.connect(database_url)

cursor = conn.cursor()

print("\nCURRENT DATABASE:")

cursor.execute("SELECT current_database();")
print(cursor.fetchone())

print("\nCURRENT USER:")

cursor.execute("SELECT current_user;")
print(cursor.fetchone())

print("\nEXPENSES TABLE COLUMNS:")

cursor.execute("""
SELECT
column_name
FROM information_schema.columns
WHERE table_name='expenses'
ORDER BY ordinal_position;
""")

for column in cursor.fetchall():
    print(column)

cursor.close()
conn.close()