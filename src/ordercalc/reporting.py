from __future__ import annotations

from decimal import Decimal
from .pricing import LineItem, calculate_subtotal, calculate_tax, calculate_total


def build_order_report(customer: str, items: list[LineItem], tax_rate: Decimal) -> dict[str, str]:
    """Build a summary dict for an order: customer, item count, and money totals."""
    return {
        "customer": customer,
        "item_count": str(len(items)),
        "subtotal": f"{calculate_subtotal(items):.2f}",
        "tax": f"{calculate_tax(items, tax_rate):.2f}",
        "total": f"{calculate_total(items, tax_rate):.2f}",
    }
