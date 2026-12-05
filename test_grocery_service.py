from types import SimpleNamespace

from app.services.grocery_service import (
    calculate_grocery_metrics
)

expenses = [

    SimpleNamespace(
        title="Milk",
        amount=10,
        category="Groceries"
    ),

    SimpleNamespace(
        title="Rice",
        amount=40,
        category="Groceries"
    ),

    SimpleNamespace(
        title="Vegetables",
        amount=25,
        category="Groceries"
    ),

    SimpleNamespace(
        title="Netflix",
        amount=15,
        category="Entertainment"
    )
]

result = calculate_grocery_metrics(
    expenses
)

print(result)