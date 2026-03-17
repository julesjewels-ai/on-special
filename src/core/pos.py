"""POS integration for tracking sales and correlating with posts."""
from typing import Dict, List


class POSIntegration:
    """POS integration for sales tracking."""

    def __init__(self) -> None:
        """Initialize the POSIntegration."""
        self.sales: Dict[str, List[float]] = {}

    def record_sale(self, post_id: str, amount: float) -> None:
        """Record a sale associated with a post."""
        if post_id not in self.sales:
            self.sales[post_id] = []
        self.sales[post_id].append(amount)
        print(f"Recorded sale of ${amount} for post {post_id}")

    def correlate_sales(self, post_id: str) -> float:
        """Correlate total sales for a specific post."""
        if post_id not in self.sales:
            return 0.0

        total = sum(self.sales[post_id])
        return total
