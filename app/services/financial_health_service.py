"""
Financial health computation.

Deterministic, transparent v1 formula (no AI). QA can assert exact outputs for
fixed inputs, so the weights below are fixed and documented.

Backward compatibility:
    The original keys `financial_health_score`, `financial_status`,
    `net_savings`, `expense_ratio`, `savings_rate` are still returned so any
    existing caller keeps working. New UI-ready keys are added alongside them.
"""

from typing import Dict


def _clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def calculate_financial_health(
    total_income: float,
    total_expenses: float,
) -> Dict:
    """
    Compute the financial-health card values.

    Parameters
    ----------
    total_income : float
        Income for the period the card represents (current month on the Home
        screen).
    total_expenses : float
        Expenses for the same period.

    Returns
    -------
    dict
        Both the legacy keys and the new UI-ready keys.
    """

    # ------------------------------------------------------
    # Core figures
    # ------------------------------------------------------

    net_savings = round(total_income - total_expenses, 2)

    if total_income > 0:
        savings_rate = round((net_savings / total_income) * 100, 2)
        expense_ratio = round((total_expenses / total_income) * 100, 2)
    else:
        # Divide-by-zero guard: no income -> neutral, not an error.
        savings_rate = 0.0
        expense_ratio = 0.0

    # ------------------------------------------------------
    # Score on a 0..1 scale (weights sum to 1.0)
    #   savings_rate : 50%  -> reward keeping money
    #   ratio_score  : 30%  -> reward spending a smaller share of income
    #   budget_score : 20%  -> no budget module exists, so this term is a
    #                          constant 1.0. It is kept as a named term so the
    #                          weighting is explicit and future-proof.
    # ------------------------------------------------------

    savings_component = _clamp(net_savings / total_income, 0.0, 1.0) if total_income > 0 else 0.0
    ratio_component = _clamp(1 - (expense_ratio / 100.0), 0.0, 1.0)
    budget_component = 1.0  # no Budget module — constant, never invented

    score_0_1 = (
        0.5 * savings_component
        + 0.3 * ratio_component
        + 0.2 * budget_component
    )

    health_score = round(score_0_1 * 10, 1)     # 0.0 .. 10.0  (the "9.8/10")
    status_percent = round(score_0_1 * 100)     # 0 .. 100     (the "92%" ring)

    # ------------------------------------------------------
    # Status label, color token, and badge
    # ------------------------------------------------------

    if status_percent >= 85:
        status = "Excellent"
        status_color = "success"
        status_badge = "Highly Optimized"
    elif status_percent >= 65:
        status = "Good"
        status_color = "info"
        status_badge = "On Track"
    elif status_percent >= 45:
        status = "Fair"
        status_color = "warning"
        status_badge = "Needs Attention"
    else:
        status = "Needs Work"
        status_color = "danger"
        status_badge = "At Risk"

    # ------------------------------------------------------
    # Return (legacy keys + new UI-ready keys)
    # ------------------------------------------------------

    return {
        # ---- legacy keys (kept for backward compatibility) ----
        "financial_health_score": status_percent,   # was 0..100
        "financial_status": status,
        "net_savings": net_savings,
        "expense_ratio": expense_ratio,
        "savings_rate": savings_rate,

        # ---- new UI-ready keys ----
        "health_score": health_score,               # 0..10
        "health_score_max": 10.0,
        "status_percent": status_percent,            # 0..100
        "monthly_savings": net_savings,
        "status_color": status_color,
        "status_badge": status_badge,
    }