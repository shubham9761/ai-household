import os


# ==========================================
# IMAGE
# ==========================================

IMAGE_EXTENSIONS = [
    ".jpg",
    ".jpeg",
    ".png",
    ".webp"
]

# ==========================================
# PDF
# ==========================================

PDF_EXTENSIONS = [
    ".pdf"
]

# ==========================================
# DOC
# ==========================================

DOC_EXTENSIONS = [
    ".doc",
    ".docx"
]

# ==========================================
# AUDIO
# ==========================================

AUDIO_EXTENSIONS = [
    ".mp3",
    ".wav",
    ".m4a",
    ".aac"
]


def process_uploaded_file(
    uploaded_file: dict
):
    """
    Detect uploaded file type.

    Route it to the correct processor.
    """

    extension = uploaded_file["extension"]

    # =====================================
    # IMAGE
    # =====================================

    if extension in IMAGE_EXTENSIONS:

        return {

    "processor": "image",

    "file_path": uploaded_file["file_path"],

    "original_filename": uploaded_file["original_filename"],

    "extension": uploaded_file["extension"],

    "content": None

}

    # =====================================
    # PDF
    # =====================================

    elif extension in PDF_EXTENSIONS:

        return {

    "processor": "pdf",

    "file_path": uploaded_file["file_path"],

    "original_filename": uploaded_file["original_filename"],

    "extension": uploaded_file["extension"],

    "content": None

}

    # =====================================
    # DOCX
    # =====================================

    elif extension in DOC_EXTENSIONS:

        return {

    "processor": "doc",

    "file_path": uploaded_file["file_path"],

    "original_filename": uploaded_file["original_filename"],

    "extension": uploaded_file["extension"],

    "content": None

}

    # =====================================
    # AUDIO
    # =====================================

    elif extension in AUDIO_EXTENSIONS:

        return {

    "processor": "audio",

    "file_path": uploaded_file["file_path"],

    "original_filename": uploaded_file["original_filename"],

    "extension": uploaded_file["extension"],

    "content": None

}

    # =====================================
    # UNKNOWN
    # =====================================

    return {

    "processor": "unknown",

    "file_path": uploaded_file["file_path"],

    "original_filename": uploaded_file["original_filename"],

    "extension": uploaded_file["extension"],

    "content": None

}