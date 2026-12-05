import re


# ==========================================
# CONFIGURATION
# ==========================================

MAX_DOCUMENT_LENGTH = 12000


# ==========================================
# CLEAN DOCUMENT
# ==========================================

def clean_document_text(
    text: str
):
    """
    Remove unnecessary whitespace
    before sending to AI.
    """

    if not text:
        return ""

    # Remove extra spaces
    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


# ==========================================
# PREPARE DOCUMENT
# ==========================================

def prepare_document_for_ai(
    text: str
):
    """
    Prepare extracted document text
    before sending it to GPT.
    """

    cleaned_text = clean_document_text(
        text
    )

    original_length = len(
        cleaned_text
    )

    truncated = False

    if original_length > MAX_DOCUMENT_LENGTH:

        cleaned_text = cleaned_text[
            :MAX_DOCUMENT_LENGTH
        ]

        truncated = True

    return {

        "prepared_text": cleaned_text,

        "original_length": original_length,

        "prepared_length": len(
            cleaned_text
        ),

        "truncated": truncated

    }