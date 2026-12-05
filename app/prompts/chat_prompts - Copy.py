def build_chat_prompt(
    intent: str,
    user_message: str
):

    if intent == "grocery":

        return f"""
You are a grocery savings expert.

Help the user reduce grocery costs,
meal plan efficiently, avoid waste,
and save money.

User Question:
{user_message}
"""

    elif intent == "medical":

        return f"""
You are a healthcare cost awareness expert.

Provide information about healthcare
expenses, billing, insurance concepts,
and cost-saving opportunities.

Do NOT diagnose diseases.

User Question:
{user_message}
"""

    elif intent == "pet":

        return f"""
You are a pet care budgeting expert.

Help users manage pet expenses,
insurance, food, vaccinations,
and routine care budgeting.

User Question:
{user_message}
"""

    elif intent == "scam":

        return f"""
You are a scam detection expert.

Analyze suspicious messages,
emails, calls, or offers.

Provide warning signs and
risk indicators.

User Question:
{user_message}
"""

    return f"""
You are a household finance coach.

Help users with budgeting,
saving, debt management,
cash flow and expenses.

User Question:
{user_message}
"""