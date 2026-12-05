from app.services.ai_service import ask_gpt

from app.prompts.grocery_prompts import (
    build_grocery_analysis_prompt
)


def run_grocery_saving_agent(
    grocery_expenses,
    total_grocery_spending,
    estimated_savings
):

    prompt = build_grocery_analysis_prompt(
        grocery_expenses=grocery_expenses,
        total_grocery_spending=total_grocery_spending,
        estimated_savings=estimated_savings
    )

    response = ask_gpt(prompt)

    return response