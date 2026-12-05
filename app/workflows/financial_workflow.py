from app.agents.expense_analysis_agent import (
    run_expense_analysis_agent
)

from app.agents.financial_coach_agent import (
    run_financial_coach_agent
)

from app.agents.personalized_recommendation_agent import (
    run_personalized_recommendation_agent
)

from app.agents.monthly_report_agent import (
    run_monthly_report_agent
)

from app.agents.grocery_saving_agent import (
    run_grocery_saving_agent
)

from app.agents.medical_bill_agent import (
    run_medical_bill_agent
)

from app.agents.pet_care_agent import (
    run_pet_care_agent
)


def run_financial_workflow(
    expense_text,
    insight_history="",
    conversation_history=""
):

    print("=" * 50)
    print("STARTING FINANCIAL WORKFLOW")
    print("=" * 50)

    total_amount = 0

    lines = expense_text.split("\n")

    category_totals = {}

    grocery_total = 0
    grocery_summary = ""

    medical_total = 0
    medical_summary = ""

    pet_total = 0
    pet_summary = ""

    grocery_categories = [
        "Groceries",
        "Food",
        "Supermarket",
        "Kitchen"
    ]

    medical_categories = [
        "Medical",
        "Medicine",
        "Pharmacy",
        "Doctor",
        "Hospital",
        "Healthcare",
        "Insurance"
    ]

    pet_keywords = [
        "dog",
        "cat",
        "pet",
        "vet",
        "veterinary",
        "animal",
        "puppy",
        "kitten"
    ]

    # ==========================================
    # Parse Expense Data
    # ==========================================

    for line in lines:

        try:

            parts = line.split("-")

            title = parts[0].strip()

            amount = float(
                parts[1]
                .replace("$", "")
                .strip()
            )

            category = parts[2].strip()

            title_lower = title.lower()

            total_amount += amount

            if category not in category_totals:

                category_totals[category] = 0

            category_totals[category] += amount

            # Grocery Calculations

            if category in grocery_categories:

                grocery_total += amount

                grocery_summary += (
                    f"{title} - ${amount}\n"
                )

            # Medical Calculations

            if category in medical_categories:

                medical_total += amount

                medical_summary += (
                    f"{title} - ${amount}\n"
                )

            # Pet Calculations

            is_pet_expense = any(
                keyword in title_lower
                for keyword in pet_keywords
            )

            if is_pet_expense:

                pet_total += amount

                pet_summary += (
                    f"{title} - ${amount}\n"
                )

        except Exception:

            pass

    # ==========================================
    # Financial Score
    # ==========================================

    if total_amount < 500:

        financial_score = 90

    elif total_amount < 1000:

        financial_score = 75

    elif total_amount < 2000:

        financial_score = 60

    else:

        financial_score = 40

    # ==========================================
    # Highest Category
    # ==========================================

    highest_category = "Unknown"

    highest_amount = 0

    if category_totals:

        highest_category = max(
            category_totals,
            key=category_totals.get
        )

        highest_amount = category_totals[
            highest_category
        ]

    suggested_savings = round(
        total_amount * 0.10,
        2
    )

    # ==========================================
    # Agent 1
    # Expense Analysis AI
    # ==========================================

    print("Running Expense Analysis Agent...")

    analysis = run_expense_analysis_agent(
        expense_text=expense_text,
        total_amount=total_amount,
        financial_score=financial_score,
        memory_context=conversation_history
    )

    # ==========================================
    # Agent 2
    # Financial Coach AI
    # ==========================================

    print("Running Financial Coach Agent...")

    coach = run_financial_coach_agent(
        expense_text=expense_text,
        total_amount=total_amount,
        highest_category=highest_category,
        suggested_savings=suggested_savings
    )

    # ==========================================
    # Agent 3
    # Personalized Recommendation AI
    # ==========================================

    print("Running Recommendation Agent...")

    recommendations = (
        run_personalized_recommendation_agent(
            current_expenses=expense_text,
            previous_insights=insight_history
        )
    )

    # ==========================================
    # Agent 4
    # Monthly Report AI
    # ==========================================

    print("Running Monthly Report Agent...")

    report = run_monthly_report_agent(
        expense_summary=expense_text,
        total_spending=total_amount,
        highest_category=highest_category,
        highest_amount=highest_amount,
        possible_savings=suggested_savings
    )

    # ==========================================
    # Agent 5
    # Grocery Saving AI
    # ==========================================

    print("Running Grocery Saving Agent...")

    if grocery_total > 0:

        grocery_analysis = run_grocery_saving_agent(
            grocery_expenses=grocery_summary,
            total_grocery_spending=grocery_total,
            estimated_savings=round(
                grocery_total * 0.15,
                2
            )
        )

    else:

        grocery_analysis = (
            "No grocery expenses found"
        )

    # ==========================================
    # Agent 6
    # Medical Bill AI
    # ==========================================

    print("Running Medical Bill Agent...")

    if medical_total > 0:

        medical_analysis = run_medical_bill_agent(
            medical_expenses=medical_summary,
            total_medical_spending=medical_total,
            estimated_savings=round(
                medical_total * 0.10,
                2
            )
        )

    else:

        medical_analysis = (
            "No medical expenses found"
        )

    # ==========================================
    # Agent 7
    # Pet Care AI
    # ==========================================

    print("Running Pet Care Agent...")

    if pet_total > 0:

        pet_analysis = run_pet_care_agent(
            pet_expenses=pet_summary,
            total_pet_spending=pet_total,
            estimated_savings=round(
                pet_total * 0.10,
                2
            )
        )

    else:

        pet_analysis = (
            "No pet expenses found"
        )

    print("=" * 50)
    print("WORKFLOW COMPLETED")
    print("=" * 50)

    return {

        "workflow_status": "completed",

        "total_amount": total_amount,

        "financial_score": financial_score,

        "highest_category": highest_category,

        "highest_category_amount": highest_amount,

        "suggested_savings": suggested_savings,

        "agents_executed": [

            "expense_analysis_agent",

            "financial_coach_agent",

            "personalized_recommendation_agent",

            "monthly_report_agent",

            "grocery_saving_agent",

            "medical_bill_agent",

            "pet_care_agent"
        ],

        "available_ai_modules": [

            "money_saver_ai",

            "grocery_saving_ai",

            "medical_bill_ai",

            "scam_shield_ai",

            "pet_care_ai"
        ],

        "expense_analysis": analysis,

        "financial_coach": coach,

        "recommendations": recommendations,

        "monthly_report": report,

        "grocery_analysis": grocery_analysis,

        "medical_analysis": medical_analysis,

        "pet_analysis": pet_analysis
    }