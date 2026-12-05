import fitz


# ==========================================
# EXTRACT PDF TEXT
# ==========================================

def extract_pdf_text(
    pdf_path: str
):
    """
    Extract all text from a PDF.
    """

    document = fitz.open(pdf_path)

    full_text = ""

    for page in document:

        full_text += page.get_text()

        full_text += "\n"

    document.close()

    return full_text


# ==========================================
# PDF ANALYSIS
# ==========================================

def analyze_pdf(
    pdf_path: str
):
    """
    Analyze uploaded PDF.
    """

    try:

        pdf_text = extract_pdf_text(
            pdf_path
        )

        return {

            "success": True,

            "text": pdf_text

        }

    except Exception as e:

        return {

            "success": False,

            "error": str(e)

        }