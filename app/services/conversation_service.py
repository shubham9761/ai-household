from sqlalchemy.orm import Session

from app.models.conversation_history import (
    ConversationHistory
)


def save_conversation(
    db: Session,
    user_message: str,
    ai_response: str
):

    new_conversation = ConversationHistory(
        user_message=user_message,
        ai_response=ai_response
    )

    db.add(new_conversation)

    db.commit()

    db.refresh(new_conversation)

    return new_conversation