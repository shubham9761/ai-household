from fastapi import APIRouter

from app.services.ai_service import ask_gpt

router = APIRouter()


@router.get("/ask-gpt")

def test_gpt():

    response = ask_gpt(
        "Give 3 smart money-saving tips for families."
    )

    return {
        "response": response
    }