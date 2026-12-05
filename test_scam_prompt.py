from app.prompts.scam_prompts import (
    build_scam_analysis_prompt
)

prompt = build_scam_analysis_prompt(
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

print(prompt)