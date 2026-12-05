from types import SimpleNamespace

from app.services.medical_service import (
    calculate_medical_metrics
)

expenses = [

    SimpleNamespace(
        title="Doctor Visit",
        amount=50,
        category="Doctor"
    ),

    SimpleNamespace(
        title="Medicine",
        amount=30,
        category="Medicine"
    ),

    SimpleNamespace(
        title="Blood Test",
        amount=40,
        category="Hospital"
    ),

    SimpleNamespace(
        title="Netflix",
        amount=15,
        category="Entertainment"
    )
]

result = calculate_medical_metrics(
    expenses
)

print(result)