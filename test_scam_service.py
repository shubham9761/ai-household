from app.services.scam_service import (
    calculate_scam_risk
)

result = calculate_scam_risk(
    """
    Your bank account is blocked.

    Verify OTP immediately.

    Click http://fake-bank.com
    """
)

print(result)