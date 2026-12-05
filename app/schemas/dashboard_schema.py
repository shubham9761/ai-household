"""
Dashboard response schemas.

These schemas mirror the Flutter Home screen 1:1. Every value the UI shows is
returned pre-computed and pre-formatted so the client never has to derive
percentages, build comparison strings, pick icons/colors, or format dates.

Design rules (per the handoff):
- One sub-object per UI card. Grouping is intentional (it mirrors the cards),
  not "unnecessary nesting".
- `*_color` / `color` / `icon` are theme-agnostic *keys* (e.g. "success",
  "home"), never hex codes or asset paths. The Flutter theme maps them to
  AppColors / icon assets, so a rebrand never needs a backend deploy.
- Money is returned as plain JSON numbers (the client casts num -> double).
- All amounts on the cards are for the **current month** (the Home screen is a
  this-month view; that is what produces the $12,850 / $4,920 / $7,930 figures).
"""

from typing import List, Optional

from pydantic import BaseModel


# ==========================================================
# 1. GREETING CARD
# ==========================================================

class GreetingCard(BaseModel):
    user_name: str
    greeting: str
    avatar: Optional[str] = None          # null -> client shows initials


# ==========================================================
# 2. INCOME CARD
# ==========================================================

class IncomeCard(BaseModel):
    total_income: float                   # current-month income
    income_change_percentage: Optional[float] = None   # null when no prior month
    income_trend: str                     # "up" | "down" | "flat" | "new"
    comparison_text: str                  # e.g. "4.2% up vs last month"


# ==========================================================
# 3. EXPENSE CARD
# ==========================================================

class ExpenseCard(BaseModel):
    total_expenses: float                 # current-month expenses
    expense_change_percentage: Optional[float] = None
    expense_trend: str                    # "up" | "down" | "flat" | "new"
    comparison_text: str                  # e.g. "6% lower than last month"
    tracked: bool = True                  # drives the "Tracked" badge in the UI


# ==========================================================
# 4. NET BALANCE CARD
# ==========================================================

class NetBalanceCard(BaseModel):
    net_balance: float                    # income - expenses (this month)
    subtitle: str                         # e.g. "Available this month"


# ==========================================================
# 5. FINANCIAL HEALTH CARD
# ==========================================================

class FinancialHealthCard(BaseModel):
    financial_status: str                 # "Excellent" | "Good" | "Fair" | "Needs Work"
    health_score: float                   # 0.0 - 10.0 (one decimal)
    health_score_max: float = 10.0
    status_percent: int                   # 0 - 100 (the "92%" ring)
    expense_ratio: float                  # expenses / income * 100
    monthly_savings: float                # this-month net savings
    status_color: str                     # token: "success" | "info" | "warning" | "danger"
    status_badge: str                     # e.g. "Highly Optimized"


# ==========================================================
# 6. SPENDING CATEGORY ITEM (sorted desc by amount)
# ==========================================================

class SpendingCategoryItem(BaseModel):
    category_name: str
    amount: float
    percentage: float
    icon: str                             # token, e.g. "home", "cart"
    color: str                            # token, e.g. "info", "warning"
    progress: float                       # 0.0 - 1.0, for the progress bar


# ==========================================================
# 7. RECENT TRANSACTION ITEM (latest five)
# ==========================================================

class RecentTransactionItem(BaseModel):
    title: str
    category: str
    amount: float
    time: str                             # pre-formatted, e.g. "Today, 10:14 AM"
    status: str                           # "Completed" | "Pending" | "AI Suggested"
    icon: str                             # category token


# ==========================================================
# (RETAINED, OPTIONAL) UPCOMING BILL
# Kept only for backward compatibility with older Flutter builds that still
# read `upcoming_bills`. Not part of the new Home contract; safe to drop once
# no client depends on it.
# ==========================================================

class UpcomingBill(BaseModel):
    title: str
    amount: float
    due_date: str                         # ISO date string


# ==========================================================
# DASHBOARD SUMMARY (mirrors the screen, card by card)
# ==========================================================

class DashboardSummary(BaseModel):
    greeting: GreetingCard
    income: IncomeCard
    expenses: ExpenseCard
    net_balance: NetBalanceCard
    financial_health: FinancialHealthCard
    spending_categories: List[SpendingCategoryItem]
    recent_transactions: List[RecentTransactionItem]

    # ---- retained for backward compatibility only ----
    total_bills: float = 0.0
    upcoming_bills: List[UpcomingBill] = []


# ==========================================================
# API RESPONSE ENVELOPE
# Kept as {success, message, data} to stay backward compatible with the rest of
# the app. Flutter's `response.data["data"]` unwrap continues to work unchanged.
# ==========================================================

class DashboardSummaryResponse(BaseModel):
    success: bool
    message: str
    data: DashboardSummary