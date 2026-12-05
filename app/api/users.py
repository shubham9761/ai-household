from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.auth.firebase_auth import (
    verify_firebase_token
)

from app.schemas.user_schema import (
    UserProfileUpdate
)

from app.services.user_service import (
    get_user_profile,
    update_user_profile
)

router = APIRouter(
    prefix="/user",
    tags=["Users"]
)


# ==========================================
# GET USER PROFILE
# ==========================================

@router.get("/profile")
def get_profile(
    user_data=Depends(
        verify_firebase_token
    ),
    db: Session = Depends(get_db)
):

    print("\n========== USER PROFILE ==========")
    print("User Data:", user_data)

    firebase_uid = user_data["uid"]

    print("Firebase UID:", firebase_uid)

    user = get_user_profile(
        db,
        firebase_uid
    )

    print("Database User:", user)

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    print("========== END ==========\n")

    return {
        "success": True,
        "data": {
            "id": user.id,
            "email": user.email,
            "full_name": user.full_name,
            "phone": user.phone,
            "created_at": user.created_at
        }
    }


# ==========================================
# UPDATE USER PROFILE
# ==========================================

@router.put("/profile")
def update_profile(
    profile_data: UserProfileUpdate,
    user_data=Depends(
        verify_firebase_token
    ),
    db: Session = Depends(get_db)
):

    print("\n========== UPDATE PROFILE ==========")
    print("User Data:", user_data)
    print("Request Body:", profile_data)

    firebase_uid = user_data["uid"]

    user = get_user_profile(
        db,
        firebase_uid
    )

    print("Database User:", user)

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    updated_user = update_user_profile(
        db=db,
        user=user,
        full_name=profile_data.full_name,
        phone=profile_data.phone
    )

    print("Updated User:", updated_user)
    print("========== END ==========\n")

    return {
        "success": True,
        "message": "Profile updated successfully",
        "data": {
            "id": updated_user.id,
            "email": updated_user.email,
            "full_name": updated_user.full_name,
            "phone": updated_user.phone
        }
    }