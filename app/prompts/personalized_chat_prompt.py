def build_personalized_chat_prompt(
    user_message,
    intent,
    context
):

    recent_insights = "\n".join(
        context["recent_ai_insights"]
    )

    return f"""
You are AI Household OS.

User Financial Profile

Total Spending:
${context['total_spending']}

Expense Count:
{context['expense_count']}

Highest Spending Category:
{context['highest_category']}

Highest Category Amount:
${context['highest_category_amount']}

Estimated Monthly Savings:
${context['estimated_monthly_savings']}

Recent AI Insights:
{recent_insights}

Detected Intent:
{intent}

User Question:
{user_message}

Provide practical, personalized and actionable advice.
"""