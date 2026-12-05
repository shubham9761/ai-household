from app.services.ai_service import ask_gpt

from app.prompts.medical_prompts import (
    build_medical_analysis_prompt
)


def run_medical_bill_agent(
    medical_expenses,
    total_medical_spending,
    estimated_savings
):

    prompt = build_medical_analysis_prompt(
        medical_expenses=medical_expenses,
        total_medical_spending=total_medical_spending,
        estimated_savings=estimated_savings
    )

    response = ask_gpt(prompt)

    return response