from app.prompts.grocery_prompts import (
    build_grocery_analysis_prompt
)

prompt = build_grocery_analysis_prompt(
    grocery_expenses="""
Milk - $10
Bread - $5
Chips - $20
Soft Drinks - $15
""",
    total_grocery_spending=50,
    estimated_savings=5
)

print(prompt)