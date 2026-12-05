from app.agents.scam_shield_agent import (
    run_scam_shield_agent
)

response = run_scam_shield_agent(

    scam_text="""
Your account is blocked.

Verify OTP immediately.

Click http://fake-bank.com
""",

    risk_score=65,

    risk_level="HIGH",

    red_flags=[
        "OTP Request",
        "Urgency Language",
        "Suspicious Link"
    ]
)

print(response)