from decimal import Decimal
import pytest
from ordercalc import LineItem, calculate_subtotal, calculate_tax, calculate_total, format_currency, format_invoice_summary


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


def test_currency_positive_cents():
    assert format_currency(1250) == "12.50"
    assert format_currency(100) == "1.00"


def test_currency_zero_cents():
    assert format_currency(0) == "0.00"


def test_currency_single_digit_cents():
    assert format_currency(5) == "0.05"
    assert format_currency(7) == "0.07"


def test_currency_negative_cents():
    assert format_currency(-505) == "-5.05"
    assert format_currency(-5) == "-0.05"


def test_currency_large_cents_stay_exact():
    big = 10**18 + 7
    parts = format_currency(big).split(".")
    assert len(parts[0]) == 17
    assert parts[1] == "07"
