from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from firebase_admin import auth

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.schemas.auth_schema import (
    FirebaseLoginRequest
)

from app.services.auth_service import (
    get_user_by_firebase_uid,
    create_user
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/firebase-login")
def firebase_login(
    payload: FirebaseLoginRequest,
    db: Session = Depends(get_db)
):

    try:

        decoded_token = auth.verify_id_token(
            payload.id_token
        )

        firebase_uid = decoded_token["uid"]

        email = decoded_token.get(
            "email",
            ""
        )

        full_name = decoded_token.get(
            "name",
            ""
        )

        user = get_user_by_firebase_uid(
            db,
            firebase_uid
        )

        if not user:

            user = create_user(
                db,
                firebase_uid,
                email,
                full_name
            )

        return {
            "success": True,
            "data": {
                "id": user.id,
                "firebase_uid": user.firebase_uid,
                "email": user.email,
                "full_name": user.full_name
            }
        }

    except Exception as e:

        raise HTTPException(
            status_code=401,
            detail=str(e)
        )