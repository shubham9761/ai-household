from app.agents.medical_bill_agent import (
    run_medical_bill_agent
)

response = run_medical_bill_agent(
    medical_expenses="""
Doctor Visit - $50
Medicine - $30
Blood Test - $40
Insurance - $100
""",
    total_medical_spending=220,
    estimated_savings=25
)

print(response)