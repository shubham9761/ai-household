from app.services.ai_service import ask_gpt

from app.prompts.pet_prompts import (
    build_pet_care_prompt
)


def run_pet_care_agent(

    pet_expenses,

    total_pet_spending,

    estimated_savings

):

    prompt = build_pet_care_prompt(

        pet_expenses=pet_expenses,

        total_pet_spending=total_pet_spending,

        estimated_savings=estimated_savings
    )

    response = ask_gpt(prompt)

    return response