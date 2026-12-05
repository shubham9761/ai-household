from openai import OpenAI

import os

from dotenv import load_dotenv

from app.services.prompt_router_service import (
    get_system_prompt
)

# ==========================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

# ==========================================
# INITIALIZE OPENAI CLIENT
# ==========================================

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

# ==========================================
# GENERAL GPT FUNCTION
# ==========================================

def ask_gpt(
    prompt: str,
    ai_route: str = "general_ai"
):
    """
    Sends a prompt to OpenAI using
    the dynamically selected system prompt.
    """

    try:

        system_prompt = get_system_prompt(
            ai_route
        )

        response = client.chat.completions.create(

            model="gpt-4.1-mini",

            messages=[

                {
                    "role": "system",
                    "content": system_prompt
                },

                {
                    "role": "user",
                    "content": prompt
                }

            ]

        )

        return response.choices[0].message.content

    except Exception as e:

        return {

            "error": str(e)

        }


# ==========================================
# AI EXPENSE CATEGORIZATION
# ==========================================

def categorize_expense(
    expense_title: str,
    description=None
):

    prompt = f"""
You are an expert expense categorization AI.

Determine the SINGLE BEST category.

Expense Title:
{expense_title}

Expense Description:
{description if description else "No description provided"}

Choose ONLY ONE category from:

Food
Shopping
Transport
Entertainment
Bills
Healthcare
Travel
Education
Other

Return ONLY the category name.

Do not explain.
"""

    response = ask_gpt(
        prompt,
        ai_route="expense_ai"
    )

    if isinstance(response, dict):

        return "Other"

    return response.strip()