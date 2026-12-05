DOCUMENT_ROUTES = {

    "receipt":
        "expense_ai",

    "invoice":
        "expense_ai",

    "medical_bill":
        "medical_ai",

    "prescription":
        "medical_ai",

    "utility_bill":
        "bill_ai",

    "bank_statement":
        "finance_ai",

    "identity_card":
        "identity_ai",

    "government_document":
        "document_ai",

    "business_card":
        "contact_ai",

    "chart":
        "analytics_ai",

    "table":
        "analytics_ai",

    "handwritten_note":
        "general_ai",

    "screenshot":
        "general_ai",

    "photo":
        "vision_ai",

    "unknown":
        "general_ai"

}


def route_document(
    document_type: str
):
    """
    Route detected document
    to the appropriate AI module.
    """

    return {

        "success": True,

        "document_type": document_type,

        "route":
        DOCUMENT_ROUTES.get(
            document_type,
            "general_ai"
        )

    }

