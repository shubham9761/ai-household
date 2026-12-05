PET_KEYWORDS = [

    "dog",

    "cat",

    "pet",

    "vet",

    "veterinary",

    "animal",

    "puppy",

    "kitten"
]


def calculate_pet_metrics(
    expenses
):

    total_pet_spending = 0

    highest_expense = ""

    highest_amount = 0

    pet_summary = ""

    for expense in expenses:

        title = expense.title.lower()

        is_pet_expense = any(
            keyword in title
            for keyword in PET_KEYWORDS
        )

        if is_pet_expense:

            total_pet_spending += expense.amount

            pet_summary += (
                f"{expense.title} - "
                f"${expense.amount}\n"
            )

            if expense.amount > highest_amount:

                highest_amount = expense.amount

                highest_expense = expense.title

    estimated_savings = round(
        total_pet_spending * 0.10,
        2
    )

    return {

        "total_pet_spending":
            total_pet_spending,

        "highest_expense":
            highest_expense,

        "highest_amount":
            highest_amount,

        "estimated_savings":
            estimated_savings,

        "pet_summary":
            pet_summary
    }