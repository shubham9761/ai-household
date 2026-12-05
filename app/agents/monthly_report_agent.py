from app.services.ai_service import ask_gpt

from app.prompts.financial_prompts import (
    build_monthly_report_prompt
)


def run_monthly_report_agent(
    expense_summary,
    total_spending,
    highest_category,
    highest_amount,
    possible_savings
):

    prompt = build_monthly_report_prompt(
        expense_summary=expense_summary,
        total_spending=total_spending,
        highest_category=highest_category,
        highest_amount=highest_amount,
        possible_savings=possible_savings
    )

    response = ask_gpt(prompt)

    return response