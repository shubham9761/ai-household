from fastapi import APIRouter
from fastapi import Depends
from fastapi import UploadFile
from fastapi import File
from fastapi import Form

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.auth.firebase_auth import (
    verify_firebase_token
)

from app.services.chat_router import (
    classify_intent,
    is_unsafe_message
)

from app.services.ai_service import (
    ask_gpt
)

from app.services.chat_service import (
    save_conversation
)

from app.services.personalized_context_service import (
    get_personalized_context
)

from app.prompts.personalized_chat_prompt import (
    build_personalized_chat_prompt
)

from app.services.file_upload_service import (
    save_uploaded_file
)

from app.services.file_processing_service import (
    process_uploaded_file
)

from app.services.multimodal_ai_service import (
    process_media
)
from app.services.attachment_service import (
    create_attachment
)

router = APIRouter(
    prefix="/chat",
    tags=["AI Chat"]
)


@router.post("/")
def chat(

    message: str | None = Form(None),

    file: UploadFile | None = File(None),

    user_data=Depends(
        verify_firebase_token
    ),

    db: Session = Depends(get_db)

):
    """
    =======================================================
    Personalized Multimodal AI Chat

    Supported Input

    • Text
    • Image
    • PDF
    • DOC / DOCX
    • Audio

    Future Support

    • OCR
    • Excel
    • CSV
    =======================================================
    """

    firebase_uid = user_data.get("uid")

    # ==========================================
    # VALIDATION
    # ==========================================

    if not message and not file:

        return {

            "success": False,

            "message": "Please enter a message or upload a file.",

            "data": None

        }

    # ==========================================
    # SAFETY CHECK
    # ==========================================

    if message and is_unsafe_message(message):

        save_conversation(

            db=db,

            firebase_uid=firebase_uid,

            user_message=message,

            ai_response="Blocked by safety filter",

            intent="unsafe",

            safety_flag="blocked"

        )

        return {

            "success": False,

            "message": "Unsafe content detected",

            "data": None

        }

    # ==========================================
    # FILE VARIABLES
    # ==========================================

    uploaded_file = None

    processed_file = None

    media_result = None

    ai_route = "general_ai"

    # ==========================================
    # FILE PROCESSING
    # ==========================================

    if file:

        try:

            uploaded_file = save_uploaded_file(
                file
            )
            
            print("\n========== STEP 1 ==========")
            print("Original filename:", file.filename)
            print("Content type:", file.content_type)
            print("Saved path:", uploaded_file)
            print("============================\n")

            attachment = create_attachment(

    db=db,

    firebase_uid=firebase_uid,

    file_name=file.filename,

    file_path=uploaded_file,

    media_type=file.content_type

)

            processed_file = process_uploaded_file(
                uploaded_file
            )
            print("\n========== STEP 2 ==========")
            print(processed_file)
            print("============================\n")

            media_result = process_media(

                processed_file=processed_file,

                user_question=message or ""

            )
            print("\n========== STEP 3 ==========")
            print(media_result)
            print("============================")

            if (

                media_result

                and

                media_result.get("success")

            ):

                ai_route = media_result["metadata"].get(

                    "ai_route",

                    "general_ai"

                )

        except Exception as e:

            return {

                "success": False,

                "message": "Could not process uploaded file.",

                "data": {

                    "error": str(e)

                }

            }

    # ==========================================
    # INTENT
    # ==========================================

    intent = classify_intent(

        message or ""

    )

    # ==========================================
    # PERSONALIZED CONTEXT
    # ==========================================

    context = get_personalized_context(

        db=db,

        firebase_uid=firebase_uid

    )

    # ==========================================
    # BUILD USER MESSAGE
    # ==========================================

    prompt_message = message or ""

    if (

        media_result

        and

        media_result.get("success")

    ):

        media_type = media_result.get(

            "media_type",

            "file"

        )

        media_content = media_result.get(

            "content",

            ""

        )

        if message:

            prompt_message = f"""
User Question:

{message}

Uploaded {media_type.upper()} Content:

{media_content}
"""

        else:

            prompt_message = f"""
The user uploaded a {media_type}.

Analyze it thoroughly.

Uploaded Content:

{media_content}

Provide:

1. Summary

2. Important information

3. Key findings

4. Practical recommendations

5. Any warnings if applicable.
"""

    elif not message:

        prompt_message = """
The user started a conversation.

Ask how you can help.
"""

    # ==========================================
    # BUILD FINAL PROMPT
    # ==========================================

    prompt = build_personalized_chat_prompt(

        user_message=prompt_message,

        intent=intent,

        context=context

    )

    # ==========================================
    # DEBUGGING
    # ==========================================

    print("\n========== AI ROUTE ==========")
    print(ai_route)

    print("\n========== FINAL PROMPT ==========")
    print(prompt)

    print("=================================\n")

    # ==========================================
    # GPT
    # ==========================================

    try:

        ai_response = ask_gpt(

            prompt=prompt,

            ai_route=ai_route

        )

    except Exception as e:

        return {

            "success": False,

            "message": "AI service unavailable",

            "data": {

                "error": str(e)

            }

        }

    # ==========================================
    # GPT ERROR
    # ==========================================

    if isinstance(

        ai_response,

        dict

    ):

        return {

            "success": False,

            "message": "AI service unavailable",

            "data": ai_response

        }

    # ==========================================
    # SAVE CHAT
    # ==========================================

    save_conversation(

        db=db,

        firebase_uid=firebase_uid,

        user_message=message or f"[File Upload] {getattr(file, 'filename', 'Unknown')}",

        ai_response=str(ai_response),

        intent=intent,

        safety_flag="safe"

    )

    # ==========================================
    # RESPONSE
    # ==========================================

    return {

        "success": True,

        "message": "Chat response generated successfully",

        "data": {

            "intent": intent,

            "ai_route": ai_route,

            "response": ai_response,

            "uploaded_file": uploaded_file,

            "processed_file": processed_file,

            "media_result": media_result

        }

    }