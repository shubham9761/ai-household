from app.agents.pet_care_agent import (
    run_pet_care_agent
)

result = run_pet_care_agent(

    pet_expenses="""
Dog Food - $80
Vet Visit - $120
Pet Shampoo - $15
Pet Toys - $25
""",

    total_pet_spending=240,

    estimated_savings=24
)

print(result)