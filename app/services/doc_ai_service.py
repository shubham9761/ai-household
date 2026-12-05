from docx import Document


# ==========================================
# EXTRACT DOCX TEXT
# ==========================================

def extract_docx_text(
    file_path: str
):
    """
    Extract text from a DOCX document.
    """

    document = Document(file_path)

    full_text = []

    for paragraph in document.paragraphs:

        if paragraph.text.strip():

            full_text.append(
                paragraph.text.strip()
            )

    return "\n".join(full_text)


# ==========================================
# ANALYZE DOCX
# ==========================================

def analyze_docx(
    file_path: str
):
    """
    Read DOCX document.
    """

    try:

        document_text = extract_docx_text(
            file_path
        )

        return {

            "success": True,

            "text": document_text

        }

    except Exception as e:

        return {

            "success": False,

            "error": str(e)

        }