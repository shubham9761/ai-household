from sqlalchemy.orm import Session

from app.models.user import User


def get_user_profile(
    db: Session,
    firebase_uid: str
):
    return (
        db.query(User)
        .filter(
            User.firebase_uid == firebase_uid
        )
        .first()
    )


def update_user_profile(
    db: Session,
    user: User,
    full_name: str = None,
    phone: str = None
):
    if full_name is not None:
        user.full_name = full_name

    if phone is not None:
        user.phone = phone

    db.commit()
    db.refresh(user)

    return user