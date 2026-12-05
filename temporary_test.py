from app.services.pdf_ai_service import analyze_pdf

result = analyze_pdf(
    "uploads/pdfs/test.pdf"
)

print(result)