from app.db.database import SessionLocal
from app.models.user import User

db = SessionLocal()

try:

    users = db.query(User).all()

    print(users)

except Exception as e:

    print(e)

finally:

    db.close()