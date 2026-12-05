SCAM_TYPES = [

    "Banking Scam",

    "OTP Scam",

    "UPI Scam",

    "Investment Scam",

    "Job Scam",

    "Shopping Scam",

    "Lottery Scam",

    "Phishing Scam",

    "Identity Theft Scam",

    "Unknown Scam"
]


def calculate_scam_risk(
    scam_text
):

    text = scam_text.lower()

    risk_score = 0

    red_flags = []

    scam_type = "Unknown Scam"

    # =====================================
    # OTP Scam
    # =====================================

    if "otp" in text:

        risk_score += 30

        red_flags.append(
            "OTP Request"
        )

        scam_type = "OTP Scam"

    # =====================================
    # Banking Scam
    # =====================================

    banking_words = [

        "bank",

        "account",

        "kyc",

        "credit card",

        "debit card"
    ]

    for word in banking_words:

        if word in text:

            risk_score += 20

            scam_type = "Banking Scam"

            red_flags.append(
                "Banking Keywords"
            )

            break

    # =====================================
    # UPI Scam
    # =====================================

    if "upi" in text:

        risk_score += 20

        scam_type = "UPI Scam"

        red_flags.append(
            "UPI Mention"
        )

    # =====================================
    # Investment Scam
    # =====================================

    investment_words = [

        "investment",

        "double money",

        "crypto",

        "returns",

        "profit"
    ]

    for word in investment_words:

        if word in text:

            risk_score += 25

            scam_type = "Investment Scam"

            red_flags.append(
                "Investment Promise"
            )

            break

    # =====================================
    # Job Scam
    # =====================================

    job_words = [

        "job",

        "registration fee",

        "work from home",

        "salary"
    ]

    for word in job_words:

        if word in text:

            risk_score += 20

            scam_type = "Job Scam"

            red_flags.append(
                "Job Offer"
            )

            break

    # =====================================
    # Lottery Scam
    # =====================================

    if "lottery" in text:

        risk_score += 25

        scam_type = "Lottery Scam"

        red_flags.append(
            "Lottery Claim"
        )

    # =====================================
    # Suspicious Link
    # =====================================

    if "http" in text:

        risk_score += 25

        red_flags.append(
            "Suspicious Link"
        )

    # =====================================
    # Urgency Language
    # =====================================

    urgency_words = [

        "urgent",

        "immediately",

        "now",

        "blocked",

        "suspended",

        "expire"
    ]

    for word in urgency_words:

        if word in text:

            risk_score += 10

            red_flags.append(
                "Urgency Language"
            )

            break

    # =====================================
    # Money Request
    # =====================================

    money_words = [

        "pay",

        "transfer",

        "deposit",

        "fee"
    ]

    for word in money_words:

        if word in text:

            risk_score += 15

            red_flags.append(
                "Money Request"
            )

            break

    # =====================================
    # Guaranteed Returns
    # =====================================

    if "guaranteed" in text:

        risk_score += 20

        red_flags.append(
            "Guaranteed Return"
        )

    # =====================================
    # Risk Level
    # =====================================

    if risk_score <= 25:

        risk_level = "LOW"

    elif risk_score <= 50:

        risk_level = "MEDIUM"

    elif risk_score <= 75:

        risk_level = "HIGH"

    else:

        risk_level = "CRITICAL"

    return {

        "risk_score": risk_score,

        "risk_level": risk_level,

        "scam_type": scam_type,

        "red_flags": red_flags
    }