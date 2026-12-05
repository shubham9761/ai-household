MEDICAL_CATEGORIES = [

    "Medical",

    "Medicine",

    "Pharmacy",

    "Doctor",

    "Hospital",

    "Healthcare",

    "Insurance"
]


def calculate_medical_metrics(
    expenses
):

    medical_expenses = []

    total_medical_spending = 0

    highest_expense = None

    highest_amount = 0

    medical_summary = ""

    for expense in expenses:

        if expense.category in MEDICAL_CATEGORIES:

            medical_expenses.append(
                expense
            )

            total_medical_spending += (
                expense.amount
            )

            medical_summary += (

                f"{expense.title} - "

                f"${expense.amount}\n"
            )

            if expense.amount > highest_amount:

                highest_amount = (
                    expense.amount
                )

                highest_expense = (
                    expense.title
                )

    estimated_savings = round(

        total_medical_spending * 0.10,

        2
    )

    return {

        "medical_expenses":
            medical_expenses,

        "medical_summary":
            medical_summary,

        "total_medical_spending":
            total_medical_spending,

        "highest_expense":
            highest_expense,

        "highest_amount":
            highest_amount,

        "estimated_savings":
            estimated_savings
    }