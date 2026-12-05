from app.prompts.pet_prompts import (
    build_pet_care_prompt
)

prompt = build_pet_care_prompt(

    pet_expenses="""
Dog Food - $80
Vet Visit - $120
Pet Shampoo - $15
Pet Toys - $25
""",

    total_pet_spending=240,

    estimated_savings=24
)

print(prompt)