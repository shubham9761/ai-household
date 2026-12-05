def build_pet_care_prompt(

    pet_expenses,

    total_pet_spending,

    estimated_savings

):

    return f"""
You are a professional Pet Care Financial Advisor.

Analyze the pet expenses below and generate a detailed Pet Care Savings Report.

PET EXPENSES:

{pet_expenses}

TOTAL PET SPENDING:

${total_pet_spending}

ESTIMATED SAVINGS:

${estimated_savings}

Generate the report using EXACTLY the following sections:

1. Pet Spending Summary

2. Highest Pet Expense Areas

3. Recurring Pet Costs

4. Pet Cost Optimization Suggestions

5. Pet Food Savings Opportunities

6. Veterinary Cost Reduction Tips

7. Preventive Care Recommendations

8. Pet Budget Recommendation

9. Estimated Monthly Savings

10. Final Summary

Requirements:

- Be practical and realistic.
- Mention unnecessary spending if detected.
- Suggest bulk purchase opportunities.
- Suggest subscription discounts where applicable.
- Recommend preventive healthcare.
- Explain potential monthly savings.
- Keep recommendations family-friendly.
- Provide clear action items.

Return a detailed and structured report.
"""