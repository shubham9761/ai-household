from app.prompts.system_prompt import (
    SYSTEM_PROMPT
)


def get_system_prompt(
    ai_route: str
):
    """
    Returns the correct system prompt
    based on the selected AI route.
    """

    # ------------------------------------
    # Expense AI
    # ------------------------------------

    if ai_route == "expense_ai":

        return SYSTEM_PROMPT

    # ------------------------------------
    # Medical AI
    # ------------------------------------

    elif ai_route == "medical_ai":

        return SYSTEM_PROMPT

    # ------------------------------------
    # Bill AI
    # ------------------------------------

    elif ai_route == "bill_ai":

        return SYSTEM_PROMPT

    # ------------------------------------
    # Finance AI
    # ------------------------------------

    elif ai_route == "finance_ai":

        return SYSTEM_PROMPT

    # ------------------------------------
    # Vision AI
    # ------------------------------------

    elif ai_route == "vision_ai":

        return SYSTEM_PROMPT

    # ------------------------------------
    # Document AI
    # ------------------------------------

    elif ai_route == "document_ai":

        return SYSTEM_PROMPT

    # ------------------------------------
    # Contact AI
    # ------------------------------------

    elif ai_route == "contact_ai":

        return SYSTEM_PROMPT

    # ------------------------------------
    # Analytics AI
    # ------------------------------------

    elif ai_route == "analytics_ai":

        return SYSTEM_PROMPT

    # ------------------------------------
    # General AI
    # ------------------------------------

    return SYSTEM_PROMPT