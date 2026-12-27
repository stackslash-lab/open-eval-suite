"""
StackSlash Hard Cost-Cap Circuit Breaker.
Prevents runaway retry loops or misconfigured scripts from burning API budgets.
"""


class BudgetCapExceeded(RuntimeError):
    """Raised when cumulative run spend exceeds the configured hard cap."""


class HardCostCap:
    def __init__(self, max_budget_usd: float) -> None:
        if max_budget_usd <= 0:
            raise ValueError("max_budget_usd must be positive")
        self.max_budget_usd = float(max_budget_usd)
        self.spent_usd = 0.0
        self.calls = 0

    def check_before_call(self, estimated_cost_usd: float = 0.0) -> None:
        if self.spent_usd + estimated_cost_usd > self.max_budget_usd:
            raise BudgetCapExceeded(
                f"HARD COST-CAP TRIPPED: spent=${self.spent_usd:.4f}, "
                f"next_est=${estimated_cost_usd:.4f}, cap=${self.max_budget_usd:.4f}"
            )

    def record(self, actual_cost_usd: float) -> None:
        self.spent_usd += max(0.0, float(actual_cost_usd))
        self.calls += 1
        if self.spent_usd > self.max_budget_usd:
            raise BudgetCapExceeded(
                f"HARD COST-CAP EXCEEDED AFTER CALL: spent=${self.spent_usd:.4f} > cap=${self.max_budget_usd:.4f}"
            )
