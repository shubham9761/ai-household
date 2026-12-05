from app.services.ai_service import ask_gpt

from app.prompts.financial_prompts import (
    build_financial_coach_prompt
)


def run_financial_coach_agent(
    expense_text,
    total_amount,
    highest_category,
    suggested_savings
):

    prompt = build_financial_coach_prompt(
        expense_text=expense_text,
        total_amount=total_amount,
        highest_category=highest_category,
        suggested_savings=suggested_savings
    )

    response = ask_gpt(prompt)

    return response