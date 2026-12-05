from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.auth.firebase_auth import (
    verify_firebase_token
)

from app.models.conversation_history import (
    ConversationHistory
)

router = APIRouter(
    tags=["Conversation History"]
)


@router.get("/conversation-history")
def get_conversation_history(

    user_data=Depends(
        verify_firebase_token
    ),

    db: Session = Depends(get_db)
):

    firebase_uid = user_data["uid"]

    conversations = (
        db.query(
            ConversationHistory
        )
        .filter(
            ConversationHistory.firebase_uid
            == firebase_uid
        )
        .order_by(
            ConversationHistory.created_at.desc()
        )
        .limit(50)
        .all()
    )

    results = []

    for conversation in conversations:

        results.append({

            "id":
                conversation.id,

            "firebase_uid":
                conversation.firebase_uid,

            "user_message":
                conversation.user_message,

            "ai_response":
                conversation.ai_response,

            "intent":
                conversation.intent,

            "safety_flag":
                conversation.safety_flag,

            "created_at":
                conversation.created_at

        })

    return {

        "success": True,

        "total_conversations":
            len(results),

        "conversation_history":
            results
    }