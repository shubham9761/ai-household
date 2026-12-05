from sqlalchemy.orm import Session

from app.models.conversation_history import (
    ConversationHistory
)


def save_conversation(
    db: Session,
    firebase_uid: str,
    user_message: str,
    ai_response: str,
    intent: str,
    safety_flag: str
):

    conversation = ConversationHistory(

        firebase_uid=firebase_uid,

        user_message=user_message,

        ai_response=ai_response,

        intent=intent,

        safety_flag=safety_flag

    )

    db.add(conversation)

    db.commit()

    db.refresh(conversation)

    return conversation