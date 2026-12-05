# Expense Analysis Prompt
def build_expense_analysis_prompt(
    expense_text,
    total_amount,
    financial_score
):

    return f"""
You are an expert AI household financial advisor.

Analyze the following household expenses carefully.

Expenses:
{expense_text}

Financial Summary:
- Total Spending: ${total_amount}
- Financial Health Score: {financial_score}/10

Your responsibilities:
- Identify unhealthy spending patterns
- Detect unnecessary expenses
- Suggest realistic savings opportunities
- Improve family budgeting behavior
- Give practical financial coaching

Return your response in this format:

1. Spending Summary
2. Wasteful Spending Areas
3. Smart Saving Recommendations
4. Monthly Budget Advice
5. Financial Health Explanation

Be realistic, practical, and family-friendly.
"""


# Financial Coaching Prompt
def build_financial_coach_prompt(
    expense_text,
    total_amount,
    highest_category,
    suggested_savings
):

    return f"""
You are an expert AI financial coach for families.

Analyze these expenses carefully.

Expenses:
{expense_text}

Financial Summary:
- Total Spending: ${total_amount}
- Highest Spending Category: {highest_category}
- Suggested Monthly Savings Goal: ${suggested_savings}

Your tasks:
1. Explain spending behavior
2. Suggest realistic monthly savings goals
3. Recommend category-wise budget improvements
4. Suggest lifestyle adjustments
5. Give long-term household financial advice

Be practical, motivating, and realistic.
"""


# Monthly Report Prompt
def build_monthly_report_prompt(
    expense_summary,
    total_spending,
    highest_category,
    highest_amount,
    possible_savings
):

    return f"""
You are an AI monthly household financial analyst.

Analyze the following monthly household expenses.

Expense Details:
{expense_summary}

Financial Overview:
- Total Monthly Spending: ${total_spending}
- Highest Spending Category: {highest_category}
- Highest Category Spending: ${highest_amount}
- Estimated Possible Savings: ${possible_savings}

Generate a professional monthly financial report.

Include:
1. Monthly Spending Overview
2. Top Spending Concerns
3. Positive Financial Habits
4. Areas to Improve
5. Savings Opportunities
6. Suggested Budget Goals
7. Overall Financial Wellness Summary

Make the report realistic, insightful,
supportive, and family-friendly.
"""