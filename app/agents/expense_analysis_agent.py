from app.services.ai_service import ask_gpt

from app.prompts.financial_prompts import (
    build_expense_analysis_prompt
)


def run_expense_analysis_agent(
    expense_text,
    total_amount,
    financial_score,
    memory_context=""
):

    prompt = build_expense_analysis_prompt(
        expense_text=expense_text,
        total_amount=total_amount,
        financial_score=financial_score
    )

    # Add memory context if available
    if memory_context:

        prompt += f"""

Previous Financial Memory:
{memory_context}

Use previous financial behavior
to provide more personalized analysis.
"""

    response = ask_gpt(prompt)

    return response