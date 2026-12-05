from app.prompts.medical_prompts import (
    build_medical_analysis_prompt
)

prompt = build_medical_analysis_prompt(
    medical_expenses="""
Doctor Visit - $50
Medicine - $30
Blood Test - $40
Insurance - $100
""",
    total_medical_spending=220,
    estimated_savings=25
)

print(prompt)