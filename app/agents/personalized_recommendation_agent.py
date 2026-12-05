from app.services.ai_service import ask_gpt


def run_personalized_recommendation_agent(
    current_expenses,
    previous_insights
):

    prompt = f"""
You are an advanced AI household financial advisor.

Current Expenses:
{current_expenses}

Previous AI Financial Insights:
{previous_insights}

Your job:
- Detect recurring financial problems
- Identify repeated overspending habits
- Compare current behavior with past behavior
- Generate personalized recommendations
- Suggest realistic improvement strategies

Return:
1. Recurring Financial Problems
2. Spending Pattern Changes
3. Personalized Savings Advice
4. Long-Term Financial Recommendations
5. Behavioral Improvement Suggestions

Be practical, supportive, and realistic.
"""

    response = ask_gpt(prompt)

    return response