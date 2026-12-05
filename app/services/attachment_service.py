from sqlalchemy.orm import Session

from app.models.attachment import Attachment


# ==========================================
# CREATE ATTACHMENT
# ==========================================

def create_attachment(
    db: Session,
    firebase_uid: str,
    file_name: str,
    file_path: str,
    media_type: str,
    document_type: str | None = None,
    ai_route: str | None = None,
    extracted_text: str | None = None,
    ai_summary: str | None = None
):

    attachment = Attachment(

        firebase_uid=firebase_uid,

        file_name=file_name,

        file_path=file_path,

        media_type=media_type,

        document_type=document_type,

        ai_route=ai_route,

        extracted_text=extracted_text,

        ai_summary=ai_summary

    )

    db.add(attachment)

    db.commit()

    db.refresh(attachment)

    return attachment


# ==========================================
# GET ATTACHMENT BY ID
# ==========================================

def get_attachment_by_id(
    db: Session,
    attachment_id: int
):

    return (

        db.query(Attachment)

        .filter(
            Attachment.id == attachment_id
        )

        .first()

    )


# ==========================================
# GET ALL ATTACHMENTS OF USER
# ==========================================

def get_user_attachments(
    db: Session,
    firebase_uid: str
):

    return (

        db.query(Attachment)

        .filter(
            Attachment.firebase_uid == firebase_uid
        )

        .order_by(
            Attachment.uploaded_at.desc()
        )

        .all()

    )


# ==========================================
# UPDATE EXTRACTED TEXT
# ==========================================

def update_extracted_text(
    db: Session,
    attachment_id: int,
    extracted_text: str
):

    attachment = get_attachment_by_id(
        db,
        attachment_id
    )

    if not attachment:
        return None

    attachment.extracted_text = extracted_text

    db.commit()

    db.refresh(attachment)

    return attachment


# ==========================================
# UPDATE AI SUMMARY
# ==========================================

def update_ai_summary(
    db: Session,
    attachment_id: int,
    ai_summary: str
):

    attachment = get_attachment_by_id(
        db,
        attachment_id
    )

    if not attachment:
        return None

    attachment.ai_summary = ai_summary

    db.commit()

    db.refresh(attachment)

    return attachment


# ==========================================
# DELETE ATTACHMENT
# ==========================================

def delete_attachment(
    db: Session,
    attachment_id: int
):

    attachment = get_attachment_by_id(
        db,
        attachment_id
    )

    if not attachment:
        return False

    db.delete(attachment)

    db.commit()

    return True