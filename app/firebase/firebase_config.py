import os
import firebase_admin
from firebase_admin import credentials

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

firebase_key_path = os.path.join(
    BASE_DIR,
    "firebase_key.json"
)

# Initialize Firebase only once
if not firebase_admin._apps:

    cred = credentials.Certificate(
        firebase_key_path
    )

    firebase_admin.initialize_app(cred)

print("Firebase initialized successfully")