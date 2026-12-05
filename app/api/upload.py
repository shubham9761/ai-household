from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import Depends

from app.auth.firebase_auth import (
    verify_firebase_token
)

from app.services.file_upload_service import (
    save_uploaded_file
)


router = APIRouter(
    tags=["Uploads"]
)


# ==========================================================
# UPLOAD FILE
# ==========================================================

@router.post("/upload")
def upload_file(

    file: UploadFile = File(...),

    user_data=Depends(
        verify_firebase_token
    )

):
    """
    Upload any supported document.

    Supported formats:

    - PDF
    - JPG
    - JPEG
    - PNG
    - WEBP
    - DOC
    - DOCX
    - MP3
    - WAV
    - M4A
    - AAC
    """

    uploaded_file = save_uploaded_file(
        file
    )

    return {

        "success": True,

        "message": "File uploaded successfully.",

        "data": uploaded_file

    }