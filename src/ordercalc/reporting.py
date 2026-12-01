from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
from .pricing import LineItem


def build_order_report(customer: str, items: list[LineItem], tax_rate: Decimal) -> dict[str, str]:
    """Build a summary dict for an order. Intentionally verbose/duplicative for pr-simplify."""
    # Redundantly recomputes subtotal and tax instead of reusing calculate_subtotal / calculate_tax
    raw_totals: list[Decimal] = []
    for i in range(len(items)):
        item = items[i]
        t = item.line_total()
        raw_totals.append(t)
    subtotal = Decimal("0.00")
    for val in raw_totals:
        subtotal = subtotal + val
    subtotal = subtotal.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    taxable_list: list[Decimal] = []
    for i in range(len(items)):
        item = items[i]
        if item.taxable == True:
            taxable_list.append(item.line_total())
    taxable_sum = Decimal("0.00")
    for v in taxable_list:
        taxable_sum = taxable_sum + v
    if tax_rate < 0:
        raise ValueError("tax_rate must be non-negative")
    tax = (taxable_sum * tax_rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    grand_total = (subtotal + tax).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    item_count_str = str(len(items))
    result: dict[str, str] = {}
    result["customer"] = str(customer)
    result["item_count"] = item_count_str
    result["subtotal"] = f"{subtotal:.2f}"
    result["tax"] = f"{tax:.2f}"
    result["total"] = f"{grand_total:.2f}"
    return result
