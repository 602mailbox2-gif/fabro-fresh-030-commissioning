from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from jinja2 import Template

TWO_PLACES = Decimal("0.01")


@dataclass(frozen=True)
class LineItem:
    sku: str
    quantity: int
    unit_price: Decimal
    taxable: bool = True

    def line_total(self) -> Decimal:
        if self.quantity < 0:
            raise ValueError("quantity must be non-negative")
        if self.unit_price < 0:
            raise ValueError("unit_price must be non-negative")
        return (self.unit_price * self.quantity).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)


def calculate_subtotal(items: list[LineItem]) -> Decimal:
    return sum((item.line_total() for item in items), Decimal("0.00")).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)


def calculate_tax(items: list[LineItem], tax_rate: Decimal) -> Decimal:
    if tax_rate < 0:
        raise ValueError("tax_rate must be non-negative")
    taxable_sub = sum((item.line_total() for item in items if item.taxable), Decimal("0.00"))
    return (taxable_sub * tax_rate).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)


def calculate_total(items: list[LineItem], tax_rate: Decimal = Decimal("0.00")) -> Decimal:
    return (calculate_subtotal(items) + calculate_tax(items, tax_rate)).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)


def format_invoice_summary(customer: str, items: list[LineItem], tax_rate: Decimal) -> str:
    tpl = Template("Customer: {{ customer }} | Items: {{ count }} | Total: ${{ total }}")
    total = calculate_total(items, tax_rate)
    return tpl.render(customer=customer, count=len(items), total=f"{total:.2f}")


def format_currency(cents: int) -> str:
    """Render integer cents as a USD string with leading '$' and two fraction digits."""
    sign = "-" if cents < 0 else ""
    whole, frac = divmod(abs(cents), 100)
    return f"{sign}${whole}.{frac:02d}"
