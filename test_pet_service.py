from app.services.pet_service import (
    calculate_pet_metrics
)


class Expense:

    def __init__(
        self,
        title,
        amount,
        category
    ):

        self.title = title

        self.amount = amount

        self.category = category


expenses = [

    Expense(
        "Dog Food",
        80,
        "Pet Food"
    ),

    Expense(
        "Vet Visit",
        120,
        "Veterinary"
    ),

    Expense(
        "Pet Shampoo",
        15,
        "Pet Supplies"
    ),

    Expense(
        "Netflix",
        20,
        "Entertainment"
    )
]

result = calculate_pet_metrics(
    expenses
)

print(result)