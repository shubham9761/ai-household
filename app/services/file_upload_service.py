import os
import uuid

from fastapi import UploadFile
from fastapi import HTTPException
from starlette import status


# ==========================================================
# CONFIGURATION
# ==========================================================

UPLOAD_FOLDER = "uploads"

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


# ==========================================================
# SUPPORTED FILE TYPES
# ==========================================================

IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp"
}

PDF_EXTENSIONS = {
    ".pdf"
}

DOC_EXTENSIONS = {
    ".doc",
    ".docx"
}

AUDIO_EXTENSIONS = {
    ".mp3",
    ".wav",
    ".m4a",
    ".aac"
}


# ==========================================================
# DETERMINE DESTINATION FOLDER
# ==========================================================

def get_destination_folder(
    extension: str
) -> str:

    if extension in IMAGE_EXTENSIONS:
        return "images"

    if extension in PDF_EXTENSIONS:
        return "pdfs"

    if extension in DOC_EXTENSIONS:
        return "docs"

    if extension in AUDIO_EXTENSIONS:
        return "audio"

    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Unsupported file type."
    )


# ==========================================================
# VALIDATE FILE SIZE
# ==========================================================

def validate_file_size(
    file: UploadFile
):

    file.file.seek(0, os.SEEK_END)
    size = file.file.tell()
    file.file.seek(0)

    if size > MAX_FILE_SIZE:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File size exceeds 10 MB."
        )


# ==========================================================
# SAVE FILE
# ==========================================================

def save_uploaded_file(
    file: UploadFile
):

    if not file.filename:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No file selected."
        )

    extension = os.path.splitext(
        file.filename
    )[1].lower()

    folder = get_destination_folder(
        extension
    )

    validate_file_size(
        file
    )

    unique_filename = (
        f"{uuid.uuid4()}{extension}"
    )

    save_directory = os.path.join(
        UPLOAD_FOLDER,
        folder
    )

    os.makedirs(
        save_directory,
        exist_ok=True
    )

    relative_path = os.path.join(
        folder,
        unique_filename
    ).replace("\\", "/")

    full_path = os.path.join(
        UPLOAD_FOLDER,
        relative_path
    )

    with open(
        full_path,
        "wb"
    ) as buffer:

        buffer.write(
            file.file.read()
        )

    return {

        "original_filename": file.filename,

        "saved_filename": unique_filename,

        "extension": extension,

        "folder": folder,

        "attachment": f"/uploads/{relative_path}"

    }