from decimal import Decimal
import pytest
from ordercalc import LineItem, calculate_subtotal, calculate_tax, calculate_total, format_invoice_summary


def test_subtotal_and_tax():
    items = [
        LineItem("WIDGET-1", 2, Decimal("19.99"), taxable=True),
        LineItem("SERVICE-1", 1, Decimal("50.00"), taxable=False),
    ]
    assert calculate_subtotal(items) == Decimal("89.98")
    assert calculate_tax(items, Decimal("0.0825")) == Decimal("3.30")
    assert calculate_total(items, Decimal("0.0825")) == Decimal("93.28")


def test_negative_quantity_raises():
    with pytest.raises(ValueError):
        LineItem("BAD", -1, Decimal("10.00")).line_total()


def test_invoice_summary():
    items = [LineItem("BOLT", 4, Decimal("2.50"), taxable=True)]
    out = format_invoice_summary("Acme", items, Decimal("0.10"))
    assert out == "Customer: Acme | Items: 1 | Total: $11.00"
