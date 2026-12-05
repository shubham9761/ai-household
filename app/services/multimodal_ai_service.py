from app.services.image_ai_service import (
    analyze_image
)

from app.services.pdf_ai_service import (
    analyze_pdf
)

from app.services.doc_ai_service import (
    analyze_docx
)

from app.services.document_ai_service import (
    prepare_document_for_ai
)

from app.services.voice_ai_service import (
    transcribe_audio
)

from app.services.ocr_service import (
    extract_text_from_image
)

from app.services.document_classifier_service import (
    classify_document
)

from app.services.document_router_service import (
    route_document
)


def process_media(
    processed_file: dict,
    user_question: str
):
    """
    =======================================================
    Unified Multimodal Processing Service

    Supported Media

    • Image
    • PDF
    • DOC / DOCX
    • Audio

    Future

    • OCR
    • Excel
    • CSV
    • Video

    Every processor returns the SAME structure.
    =======================================================
    """

    if not processed_file:

        return None

    processor = processed_file.get("processor")

    file_path = processed_file.get("file_path")

    original_filename = processed_file.get("original_filename")

    extension = processed_file.get("extension")

    # ======================================================
    # IMAGE
    # ======================================================

    if processor == "image":

        # --------------------------------------
        # DOCUMENT CLASSIFICATION
        # --------------------------------------

        document_result = classify_document(
            file_path
        )

        # --------------------------------------
        # SMART ROUTER
        # --------------------------------------

        routing_result = route_document(
            document_result.get(
                "document_type",
                "unknown"
            )
        )

        # --------------------------------------
        # OCR
        # --------------------------------------

        ocr_result = extract_text_from_image(
            file_path
        )

        # --------------------------------------
        # IMAGE UNDERSTANDING
        # --------------------------------------

        image_result = analyze_image(

            image_path=file_path,

            user_question=user_question

        )

        if not image_result.get("success"):

            return {

                "success": False,

                "media_type": "image",

                "content": None,

                "metadata": {

                    "file_name": original_filename,

                    "extension": extension

                },

                "error": image_result.get(
                    "error",
                    "Image analysis failed."
                )

            }

        # --------------------------------------
        # OCR TEXT
        # --------------------------------------

        extracted_text = ""

        if ocr_result and ocr_result.get("success"):

            extracted_text = ocr_result.get(
                "text",
                ""
            ) or ""

        # --------------------------------------
        # IMAGE DESCRIPTION
        # --------------------------------------

        description = image_result.get(
            "description",
            ""
        )

        # --------------------------------------
        # COMBINED CONTENT
        # --------------------------------------

        combined_content = f"""
DOCUMENT TYPE

{document_result.get("document_type", "unknown")}

-------------------------------------

AI ROUTE

{routing_result.get("route")}

-------------------------------------

OCR TEXT

{extracted_text}

-------------------------------------

IMAGE UNDERSTANDING

{description}
"""

        # --------------------------------------
        # DEBUG
        # --------------------------------------

        print("\n========== DOCUMENT ==========")
        print(document_result)

        print("\n========== ROUTER ==========")
        print(routing_result)

        print("\n========== OCR ==========")
        print(ocr_result)

        print("\n========== IMAGE ==========")
        print(image_result)

        print("\n========== FINAL ==========")
        print(combined_content)

        # --------------------------------------
        # RETURN
        # --------------------------------------

        return {

            "success": True,

            "media_type": "image",

            "content": combined_content,

            "metadata": {

                "file_name": original_filename,

                "extension": extension,

                "document_type":
                    document_result.get(
                        "document_type",
                        "unknown"
                    ),

                "ai_route":
                    routing_result.get(
                        "route"
                    ),

                "ocr_success":
                    ocr_result.get(
                        "success",
                        False
                    ),

                "ocr_characters":
                    len(extracted_text),

                "vision_success":
                    image_result.get(
                        "success",
                        False
                    )

            }

        }

    # ======================================================
    # PDF
    # ======================================================

    elif processor == "pdf":

        result = analyze_pdf(
            file_path
        )

        if not result.get("success"):

            return {

                "success": False,

                "media_type": "pdf",

                "content": None,

                "metadata": {

                    "file_name": original_filename,

                    "extension": extension

                },

                "error": result.get(
                    "error",
                    "PDF analysis failed."
                )

            }

        prepared_document = prepare_document_for_ai(
            result.get("text")
        )

        return {

            "success": True,

            "media_type": "pdf",

            "content": prepared_document.get(
                "prepared_text"
            ),

            "metadata": {

                "file_name": original_filename,

                "extension": extension,

                "original_length":
                    prepared_document.get(
                        "original_length"
                    ),

                "prepared_length":
                    prepared_document.get(
                        "prepared_length"
                    ),

                "truncated":
                    prepared_document.get(
                        "truncated"
                    )

            }

        }

    # ======================================================
    # DOC / DOCX
    # ======================================================

    elif processor == "doc":

        result = analyze_docx(
            file_path
        )

        if not result.get("success"):

            return {

                "success": False,

                "media_type": "doc",

                "content": None,

                "metadata": {

                    "file_name": original_filename,

                    "extension": extension

                },

                "error": result.get(
                    "error",
                    "Document analysis failed."
                )

            }

        prepared_document = prepare_document_for_ai(
            result.get("text")
        )

        return {

            "success": True,

            "media_type": "doc",

            "content": prepared_document.get(
                "prepared_text"
            ),

            "metadata": {

                "file_name": original_filename,

                "extension": extension,

                "original_length":
                    prepared_document.get(
                        "original_length"
                    ),

                "prepared_length":
                    prepared_document.get(
                        "prepared_length"
                    ),

                "truncated":
                    prepared_document.get(
                        "truncated"
                    )

            }

        }

    # ======================================================
    # AUDIO
    # ======================================================

    elif processor == "audio":

        result = transcribe_audio(
            file_path
        )

        if not result.get("success"):

            return {

                "success": False,

                "media_type": "audio",

                "content": None,

                "metadata": {

                    "file_name": original_filename,

                    "extension": extension

                },

                "error": result.get(
                    "error",
                    "Audio transcription failed."
                )

            }

        return {

            "success": True,

            "media_type": "audio",

            "content": result.get(
                "transcript"
            ),

            "metadata": {

                "file_name": original_filename,

                "extension": extension,

                "language":
                    result.get(
                        "language"
                    ),

                "duration":
                    result.get(
                        "duration"
                    )

            }

        }

    # ======================================================
    # UNKNOWN
    # ======================================================

    return {

        "success": False,

        "media_type": "unknown",

        "content": None,

        "metadata": {

            "file_name": original_filename,

            "extension": extension

        },

        "error": "Unsupported media type."

    }