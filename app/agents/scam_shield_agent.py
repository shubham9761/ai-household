from app.services.ai_service import ask_gpt

from app.prompts.scam_prompts import (
    build_scam_analysis_prompt
)


def run_scam_shield_agent(
    scam_text,
    risk_score,
    risk_level,
    red_flags
):

    prompt = build_scam_analysis_prompt(
        scam_text=scam_text,
        risk_score=risk_score,
        risk_level=risk_level,
        red_flags=red_flags
    )

    response = ask_gpt(
        prompt
    )

    return response